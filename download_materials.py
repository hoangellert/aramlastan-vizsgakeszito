#!/usr/bin/env python3
"""
BMEGEATBM21 (Áramlástan) tananyag-letöltő és rendszerező script.

Rekurzívan bejárja a megadott BME Áramlástan Tanszék Neptun oldalt
(könyvtárlistákat és tárgyhoz kapcsolódó HTML aloldalakat is),
letölti az összes tananyagot, és átlátható mappastruktúrába rendezi őket.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from collections import deque
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote, urldefrag, urljoin, urlparse

import requests
from bs4 import BeautifulSoup

DEFAULT_BASE_URL = "http://simba.ara.bme.hu/neptun/BMEGEATBM21/MAGYAR/2026-2027-I/"
DEFAULT_OUTPUT_DIR = Path("tananyagok")

# Top-level mappa átnevezések a szebb rendszerezéshez
TOP_LEVEL_FOLDER_MAP = {
    "admin": "01_Adminisztracio",
    "elm": "02_Elmelet",
    "elmelet": "02_Elmelet",
    "gyak": "03_Gyakorlat",
    "gyakorlat": "03_Gyakorlat",
    "lab": "04_Labor",
    "labor": "04_Labor",
    "vizsga": "05_Vizsga",
    "zh": "06_ZH",
    "hf": "07_Hazi_feladat",
    "egyeb": "99_Egyeb",
}

# Általános weboldal-díszítő / navigációs elemek, amiket nem kell letölteni
IGNORED_EXTENSIONS = {
    ".php", ".asp", ".aspx", ".jsp", ".cgi",
}

IGNORED_PATH_PREFIXES = (
    "/icons/",
    "/oktatas/tantargy/NEPTUN/formatting/",
)

# Nem letöltendő statikus oldal-ikonok/stílusok
PAGE_ASSET_EXTENSIONS = {".css", ".js", ".ico"}

INVALID_FILENAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


@dataclass
class FoundFile:
    url: str
    rel_dir: str
    filename: str
    dest_path: str
    size_bytes: int | None = None
    content_type: str = ""
    status: str = "pending"
    error: str = ""
    source_page: str = ""


@dataclass
class ExternalLink:
    url: str
    text: str
    source_page: str


@dataclass
class NoticeEntry:
    url: str
    kind: str  # "empty_notice_file" | "empty_notice_dir"
    name: str
    source_page: str


@dataclass
class CrawlResult:
    base_url: str
    visited_pages: list[str] = field(default_factory=list)
    files: list[FoundFile] = field(default_factory=list)
    notices: list[NoticeEntry] = field(default_factory=list)
    external_links: list[ExternalLink] = field(default_factory=list)
    errors: list[dict[str, str]] = field(default_factory=list)


def normalize_url(url: str) -> str:
    url, _ = urldefrag(url.strip())
    return url


def decode_segment(segment: str) -> str:
    """URL szegmens dekódolása UTF-8, fallbackként cp1250/iso-8859-2 használatával."""
    raw_bytes = bytearray()
    i = 0
    while i < len(segment):
        if segment[i] == "%" and i + 2 < len(segment):
            try:
                raw_bytes.append(int(segment[i + 1 : i + 3], 16))
                i += 3
                continue
            except ValueError:
                pass
        raw_bytes.extend(segment[i].encode("utf-8"))
        i += 1
    for enc in ("utf-8", "cp1250", "iso-8859-2"):
        try:
            return raw_bytes.decode(enc)
        except UnicodeDecodeError:
            continue
    return unquote(segment, errors="replace")


def sanitize_segment(name: str) -> str:
    name = name.strip()
    name = INVALID_FILENAME_CHARS.sub("_", name)
    name = re.sub(r"\s+", " ", name)
    name = name.rstrip(". ")
    return name or "unnamed"


def decode_html(response: requests.Response) -> str:
    """Magyar régi Apache oldalak (ISO-8859-2 / cp1250) megbízható dekódolása."""
    content = response.content
    ct = (response.headers.get("Content-Type") or "").lower()
    if "charset=" in ct:
        enc = ct.split("charset=", 1)[1].split(";", 1)[0].strip()
        try:
            return content.decode(enc)
        except (LookupError, UnicodeDecodeError):
            pass

    # HTML meta charset ellenőrzése
    head_sample = content[:4096].decode("ascii", errors="ignore")
    m = re.search(r'charset=["\']?([a-zA-Z0-9._-]+)', head_sample, re.IGNORECASE)
    if m:
        try:
            return content.decode(m.group(1))
        except (LookupError, UnicodeDecodeError):
            pass

    for enc in ("utf-8", "cp1250", "iso-8859-2", "latin-1"):
        try:
            return content.decode(enc)
        except UnicodeDecodeError:
            continue
    return content.decode("utf-8", errors="replace")


def is_apache_sort_or_parent_link(href: str, text: str) -> bool:
    if not href:
        return True
    if href.startswith(("?", "#", "mailto:", "javascript:", "tel:")):
        return True
    text_lower = text.strip().lower()
    if text_lower in {"parent directory", "name", "last modified", "size", "description"}:
        return True
    return False


def is_within_base(url: str, base_url: str) -> bool:
    p = urlparse(url)
    b = urlparse(base_url)
    if p.scheme not in ("http", "https") or p.netloc.lower() != b.netloc.lower():
        return False
    return p.path.startswith(b.path)


YEAR_PATTERN = re.compile(r"(?<!\d)(20\d{2})\d{4}(?!\d)")


def extract_year_from_filename(filename: str) -> str | None:
    m = YEAR_PATTERN.search(filename)
    return m.group(1) if m else None


def compute_dest_relative_path(url: str, base_url: str, map_folders: bool = True) -> tuple[str, str]:
    """Visszaadja a (relatív mappa, fájlnév) párost a letöltési gyökérmappához képest."""
    p = urlparse(url)
    b = urlparse(base_url)
    rel = p.path[len(b.path) :] if p.path.startswith(b.path) else p.path.lstrip("/")
    segments = [sanitize_segment(decode_segment(s)) for s in rel.split("/") if s]
    if not segments:
        return "", "index.html"

    filename = segments[-1]
    dirs = segments[:-1]

    if map_folders and dirs:
        top_key = dirs[0].lower()
        rest = [s.lower() for s in dirs[1:]]
        fname_lower = filename.lower()

        if top_key in ("admin", "adminisztracio"):
            rel_dir = "01_Adminisztracio"
        elif top_key in ("elm", "elmelet"):
            if rest and rest[0] == "fakzh":
                if len(rest) >= 2 and rest[1] == "korabbiak":
                    year = extract_year_from_filename(filename)
                    rel_dir = f"06_Fakultativ_ZH/Korabbiak/{year}" if year else "06_Fakultativ_ZH/Korabbiak"
                else:
                    rel_dir = "06_Fakultativ_ZH/2026-2027-I"
            elif "eloadas" in fname_lower:
                rel_dir = "02_Elmelet/Eloadasok"
            else:
                rel_dir = "02_Elmelet/Jegyzet_es_segedanyag"
        elif top_key in ("gyak", "gyakorlat"):
            if "feladatgyujtemeny" in fname_lower:
                rel_dir = "03_Gyakorlat/Feladatgyujtemenyek"
            elif "gyak" in fname_lower and "peldak" in fname_lower:
                rel_dir = "03_Gyakorlat/Gyakorlati_peldak"
            else:
                rel_dir = "03_Gyakorlat"
        elif top_key in ("lab", "labor"):
            rel_dir = "04_Labor"
        elif top_key == "vizsga":
            if rest and "korabbi" in rest[0]:
                year = extract_year_from_filename(filename)
                rel_dir = (
                    f"05_Vizsga/Korabbi_minta_vizsgasorok/{year}"
                    if year
                    else "05_Vizsga/Korabbi_minta_vizsgasorok"
                )
            else:
                rel_dir = "05_Vizsga/Tetelsor_es_kovetelmenyek"
        else:
            mapped_dirs = [TOP_LEVEL_FOLDER_MAP.get(top_key, dirs[0])] + dirs[1:]
            rel_dir = "/".join(mapped_dirs)
        return rel_dir, filename

    rel_dir = "/".join(dirs)
    return rel_dir, filename


def is_html_directory_listing(soup: BeautifulSoup) -> bool:
    """Felismeri az Apache könyvtárlistázó oldalakat."""
    if soup.find("pre") and soup.find("a", string=re.compile(r"Parent Directory", re.I)):
        return True
    title = (soup.title.string or "") if soup.title else ""
    if title.strip().lower().startswith("index of "):
        return True
    return False


def extract_links_from_html(html: str, page_url: str) -> tuple[list[tuple[str, str]], bool]:
    """Kinyeri a hivatkozásokat a HTML oldalról. Visszaadja: ([(abs_url, text)], is_dir_listing)."""
    soup = BeautifulSoup(html, "html.parser")
    is_listing = is_html_directory_listing(soup)
    links: list[tuple[str, str]] = []
    seen: set[str] = set()

    # Apache listingnél főként a <pre> blokkban vannak a tényleges elemek
    containers: Iterable = [soup.find("pre")] if (is_listing and soup.find("pre")) else [soup]
    for container in containers:
        if container is None:
            continue
        for a in container.find_all("a", href=True):
            href = a["href"].strip()
            text = a.get_text(" ", strip=True)
            if is_apache_sort_or_parent_link(href, text):
                continue
            abs_url = normalize_url(urljoin(page_url, href))
            if abs_url not in seen:
                seen.add(abs_url)
                links.append((abs_url, text))

    # Könyvtárlistázáson kívül eső, esetlegesen kézzel beírt linkek is jöhetnek (pl. külső anyagok)
    if is_listing:
        pre = soup.find("pre")
        for a in soup.find_all("a", href=True):
            if pre and a in pre.descendants:
                continue
            href = a["href"].strip()
            text = a.get_text(" ", strip=True)
            if is_apache_sort_or_parent_link(href, text):
                continue
            abs_url = normalize_url(urljoin(page_url, href))
            # A fejléc-logó "/" linkjét hagyjuk ki
            if urlparse(abs_url).path in ("/", ""):
                continue
            if abs_url not in seen:
                seen.add(abs_url)
                links.append((abs_url, text))

    return links, is_listing


def looks_like_directory_url(url: str) -> bool:
    path = urlparse(url).path
    if path.endswith("/"):
        return True
    last = path.rsplit("/", 1)[-1]
    return last != "" and "." not in last


def create_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": (
                "Mozilla/5.0 (compatible; BME-CourseMaterialDownloader/1.0; "
                "+http://simba.ara.bme.hu)"
            )
        }
    )
    return session


def request_with_retries(
    session: requests.Session,
    method: str,
    url: str,
    retries: int = 3,
    timeout: int = 30,
    stream: bool = False,
) -> requests.Response:
    last_exc: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            resp = session.request(method, url, timeout=timeout, stream=stream, allow_redirects=True)
            if resp.status_code >= 500 and attempt < retries:
                resp.close()
                time.sleep(1.5 * attempt)
                continue
            return resp
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < retries:
                time.sleep(1.5 * attempt)
            else:
                raise
    assert last_exc is not None
    raise last_exc


def crawl_course(
    session: requests.Session,
    base_url: str,
    output_dir: Path,
    map_folders: bool = True,
    delay: float = 0.1,
    save_html_pages: bool = True,
) -> CrawlResult:
    base_url = normalize_url(base_url)
    if not base_url.endswith("/"):
        base_url += "/"

    result = CrawlResult(base_url=base_url)
    queue: deque[str] = deque([base_url])
    visited_urls: set[str] = set()
    discovered_files: dict[str, FoundFile] = {}
    seen_external: set[str] = set()

    while queue:
        current_url = queue.popleft()
        if current_url in visited_urls:
            continue
        visited_urls.add(current_url)

        parsed_curr = urlparse(current_url)
        if any(parsed_curr.path.startswith(prefix) for prefix in IGNORED_PATH_PREFIXES):
            continue

        ext = Path(unquote(parsed_curr.path)).suffix.lower()
        if ext in PAGE_ASSET_EXTENSIONS or ext in IGNORED_EXTENSIONS:
            continue

        # Ha biztosan nem könyvtár/HTML, csak HEAD-del lekérdezzük a méretét
        is_likely_page = looks_like_directory_url(current_url) or ext in {".html", ".htm", ".xhtml"}

        if not is_likely_page:
            try:
                head = request_with_retries(session, "HEAD", current_url, timeout=20)
                size_hdr = head.headers.get("Content-Length")
                size = int(size_hdr) if (size_hdr and size_hdr.isdigit()) else None
                ct = (head.headers.get("Content-Type") or "").split(";", 1)[0].strip()
                head.close()
                if head.status_code == 404:
                    result.errors.append({"url": current_url, "error": "HTTP 404"})
                    continue
                if "text/html" in ct.lower():
                    is_likely_page = True
                else:
                    rel_dir, filename = compute_dest_relative_path(current_url, base_url, map_folders)
                    # Üres tájékoztató placeholder fájlok kiszűrése (pl. "TAD-a-GPK Tanulmányi Portálon! (oktatas.gpk.bme.hu)")
                    if size == 0 and ct.lower().startswith("text/plain"):
                        result.notices.append(
                            NoticeEntry(
                                url=current_url,
                                kind="empty_notice_file",
                                name=filename,
                                source_page=current_url.rsplit("/", 1)[0] + "/",
                            )
                        )
                        continue
                    dest = str(output_dir / rel_dir / filename) if rel_dir else str(output_dir / filename)
                    discovered_files[current_url] = FoundFile(
                        url=current_url,
                        rel_dir=rel_dir,
                        filename=filename,
                        dest_path=dest,
                        size_bytes=size,
                        content_type=ct,
                    )
                    if delay > 0:
                        time.sleep(delay * 0.5)
                    continue
            except requests.RequestException as exc:
                result.errors.append({"url": current_url, "error": str(exc)})
                continue

        # HTML oldal / könyvtárlista letöltése és bejárása
        try:
            resp = request_with_retries(session, "GET", current_url, timeout=30)
            if resp.status_code != 200:
                result.errors.append({"url": current_url, "error": f"HTTP {resp.status_code}"})
                resp.close()
                continue

            ct = (resp.headers.get("Content-Type") or "").split(";", 1)[0].strip().lower()
            final_url = normalize_url(resp.url)
            if final_url != current_url:
                visited_urls.add(final_url)

            if "text/html" not in ct and not looks_like_directory_url(final_url):
                # Átirányított vagy kiterjesztés nélküli bináris fájl
                size_hdr = resp.headers.get("Content-Length")
                size = int(size_hdr) if (size_hdr and size_hdr.isdigit()) else None
                rel_dir, filename = compute_dest_relative_path(final_url, base_url, map_folders)
                dest = str(output_dir / rel_dir / filename) if rel_dir else str(output_dir / filename)
                discovered_files[final_url] = FoundFile(
                    url=final_url,
                    rel_dir=rel_dir,
                    filename=filename,
                    dest_path=dest,
                    size_bytes=size,
                    content_type=ct,
                )
                resp.close()
                continue

            html = decode_html(resp)
            resp.close()
            result.visited_pages.append(final_url)

            links, is_listing = extract_links_from_html(html, final_url)
            print(f"[SCAN] {final_url} ({'könyvtár' if is_listing else 'HTML oldal'}, {len(links)} link)", flush=True)

            # Üres könyvtár (gyakran tájékoztató mappanév, pl. "moodle-ban!/")
            if is_listing and len(links) == 0 and final_url != base_url:
                dir_name = decode_segment(final_url.rstrip("/").rsplit("/", 1)[-1])
                result.notices.append(
                    NoticeEntry(
                        url=final_url,
                        kind="empty_notice_dir",
                        name=dir_name,
                        source_page=final_url.rstrip("/").rsplit("/", 1)[0] + "/",
                    )
                )

            # Ha nem automatikus Apache könyvtárlista, hanem tényleges tananyag HTML oldal, elmenthetjük
            if save_html_pages and not is_listing and is_within_base(final_url, base_url):
                rel_dir, filename = compute_dest_relative_path(final_url, base_url, map_folders)
                if not filename.lower().endswith((".html", ".htm")):
                    filename = f"{filename}.html"
                dest = str(output_dir / rel_dir / filename) if rel_dir else str(output_dir / filename)
                discovered_files[final_url] = FoundFile(
                    url=final_url,
                    rel_dir=rel_dir,
                    filename=filename,
                    dest_path=dest,
                    size_bytes=len(html.encode("utf-8")),
                    content_type="text/html",
                    source_page=current_url,
                )

            for link_url, link_text in links:
                if link_url in visited_urls or link_url in discovered_files:
                    continue
                p = urlparse(link_url)
                if any(p.path.startswith(prefix) for prefix in IGNORED_PATH_PREFIXES):
                    continue
                if is_within_base(link_url, base_url):
                    if link_url not in queue:
                        queue.append(link_url)
                else:
                    if link_url not in seen_external:
                        seen_external.add(link_url)
                        result.external_links.append(
                            ExternalLink(url=link_url, text=link_text, source_page=final_url)
                        )

            if delay > 0:
                time.sleep(delay)

        except requests.RequestException as exc:
            result.errors.append({"url": current_url, "error": str(exc)})
            print(f"[HIBA] {current_url}: {exc}", flush=True)

    result.files = sorted(discovered_files.values(), key=lambda f: (f.rel_dir.lower(), f.filename.lower()))
    return result


def human_size(num: int | None) -> str:
    if num is None:
        return "ismeretlen"
    value = float(num)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024
    return f"{value:.1f} GB"


def download_files(
    session: requests.Session,
    crawl: CrawlResult,
    delay: float = 0.1,
) -> None:
    total = len(crawl.files)
    for idx, f in enumerate(crawl.files, start=1):
        dest = Path(f.dest_path)
        dest.parent.mkdir(parents=True, exist_ok=True)

        # Ha már létezik azonos mérettel, kihagyjuk
        if dest.exists() and f.size_bytes is not None and dest.stat().st_size == f.size_bytes:
            f.status = "skipped_existing"
            print(f"[{idx}/{total}] SKIP (már megvan): {dest} ({human_size(f.size_bytes)})", flush=True)
            continue

        tmp_dest = dest.with_suffix(dest.suffix + ".part")
        try:
            resp = request_with_retries(session, "GET", f.url, timeout=60, stream=True)
            if resp.status_code != 200:
                f.status = "failed"
                f.error = f"HTTP {resp.status_code}"
                resp.close()
                print(f"[{idx}/{total}] HIBA ({f.error}): {f.url}", flush=True)
                continue

            if f.content_type == "text/html":
                html_text = decode_html(resp)
                resp.close()
                dest.write_text(html_text, encoding="utf-8")
                f.size_bytes = dest.stat().st_size
                f.status = "downloaded"
                print(f"[{idx}/{total}] OK (HTML): {dest} ({human_size(f.size_bytes)})", flush=True)
            else:
                size_hdr = resp.headers.get("Content-Length")
                expected_size = int(size_hdr) if (size_hdr and size_hdr.isdigit()) else f.size_bytes
                ct = (resp.headers.get("Content-Type") or "").split(";", 1)[0].strip()
                if ct:
                    f.content_type = ct

                written = 0
                with tmp_dest.open("wb") as fh:
                    for chunk in resp.iter_content(chunk_size=65536):
                        if chunk:
                            fh.write(chunk)
                            written += len(chunk)
                resp.close()

                tmp_dest.replace(dest)
                f.size_bytes = written
                if dest.suffix.lower() == ".pdf":
                    with dest.open("rb") as pf:
                        magic = pf.read(5)
                    if not magic.startswith(b"%PDF-"):
                        f.status = "failed"
                        f.error = f"Érvénytelen PDF fejléc: {magic!r}"
                        print(f"[{idx}/{total}] HIBA ({f.error}): {dest}", flush=True)
                        continue
                if expected_size is not None and written != expected_size:
                    f.status = "downloaded_size_mismatch"
                    f.error = f"várt: {expected_size}, kapott: {written}"
                else:
                    f.status = "downloaded"
                print(f"[{idx}/{total}] OK: {dest} ({human_size(written)})", flush=True)

            if delay > 0:
                time.sleep(delay)

        except Exception as exc:
            if tmp_dest.exists():
                tmp_dest.unlink(missing_ok=True)
            f.status = "failed"
            f.error = str(exc)
            print(f"[{idx}/{total}] HIBA: {f.url} -> {exc}", flush=True)


def write_reports(crawl: CrawlResult, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    # Ha a labor könyvtárban csak üres tájékoztató mappa volt (pl. moodle-ban!/), hozzunk létre README-t
    lab_notices = [n for n in crawl.notices if "/lab/" in n.url.lower()]
    if lab_notices:
        lab_dir = output_dir / "04_Labor"
        lab_dir.mkdir(parents=True, exist_ok=True)
        lab_readme = [
            "# 04 – Labor",
            "",
            "A tanszéki szerveren a `lab/` mappában nem voltak letölthető fájlok, csak az alábbi üres tájékoztató bejegyzés(ek):",
            "",
        ]
        for n in lab_notices:
            lab_readme.append(f"- `{n.name}` ([forrás]({n.url}))")
        lab_readme.append("")
        lab_readme.append("A laboratóriumi anyagok a tárgy Moodle felületén érhetők el.")
        (lab_dir / "README.md").write_text("\n".join(lab_readme) + "\n", encoding="utf-8")

    # JSON manifest
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "base_url": crawl.base_url,
                "visited_pages_count": len(crawl.visited_pages),
                "visited_pages": crawl.visited_pages,
                "files_count": len(crawl.files),
                "total_size_bytes": sum(f.size_bytes or 0 for f in crawl.files),
                "files": [asdict(f) for f in crawl.files],
                "notices": [asdict(n) for n in crawl.notices],
                "external_links": [asdict(l) for l in crawl.external_links],
                "errors": crawl.errors,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # Olvasható Markdown tartalomjegyzék
    md_lines: list[str] = [
        "# BMEGEATBM21 – Áramlástan tananyag tartalomjegyzék",
        "",
        f"- **Forrásoldal:** {crawl.base_url}",
        f"- **Bejárt oldalak/mappák száma:** {len(crawl.visited_pages)}",
        f"- **Talált/letöltött fájlok száma:** {len(crawl.files)}",
        f"- **Összméret:** {human_size(sum(f.size_bytes or 0 for f in crawl.files))}",
        "",
    ]

    grouped: dict[str, list[FoundFile]] = {}
    for f in crawl.files:
        key = f.rel_dir or "(gyökér)"
        grouped.setdefault(key, []).append(f)

    for folder in sorted(grouped.keys()):
        md_lines.append(f"## {folder}")
        md_lines.append("")
        md_lines.append("| Fájl | Méret | Státusz | Forrás |")
        md_lines.append("| --- | ---: | --- | --- |")
        for f in grouped[folder]:
            rel_link = f"{f.rel_dir}/{f.filename}" if f.rel_dir else f.filename
            md_lines.append(
                f"| [{f.filename}](<{rel_link}>) | {human_size(f.size_bytes)} | {f.status} | [link]({f.url}) |"
            )
        md_lines.append("")

    if crawl.notices:
        md_lines.append("## Üres tájékoztató bejegyzések a szerveren")
        md_lines.append("")
        md_lines.append("Az alábbi elemek a szerveren 0 bájtos üres fájlként vagy üres mappaként szerepelnek (tájékoztató üzenetek), ezért nem kerültek fájlként letöltésre:")
        md_lines.append("")
        for n in crawl.notices:
            kind_hu = "üres mappa" if n.kind == "empty_notice_dir" else "üres fájl"
            md_lines.append(f"- `{n.name}` ({kind_hu}) – [forrás]({n.url})")
        md_lines.append("")

    if crawl.external_links:
        md_lines.append("## Külső / aloldalon kívüli hivatkozások")
        md_lines.append("")
        for ext in crawl.external_links:
            label = ext.text or ext.url
            md_lines.append(f"- [{label}]({ext.url}) (innen: {ext.source_page})")
        md_lines.append("")

    if crawl.errors:
        md_lines.append("## Hibák")
        md_lines.append("")
        for err in crawl.errors:
            md_lines.append(f"- `{err['url']}`: {err['error']}")
        md_lines.append("")

    (output_dir / "TARTALOMJEGYZEK.md").write_text("\n".join(md_lines), encoding="utf-8")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Rekurzív tananyag-letöltő és rendszerező a BMEGEATBM21 oldalhoz."
    )
    parser.add_argument("--url", default=DEFAULT_BASE_URL, help="Kiindulási URL")
    parser.add_argument("--out", default=str(DEFAULT_OUTPUT_DIR), help="Célmappa")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Csak feltérképezés és lista készítése letöltés nélkül",
    )
    parser.add_argument(
        "--no-map-folders",
        action="store_true",
        help="Eredeti mappanevek megtartása átnevezés nélkül",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.1,
        help="Késleltetés kérések között másodpercben (alapért.: 0.1)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    output_dir = Path(args.out)
    session = create_session()

    print(f"Bejárás indítása: {args.url}", flush=True)
    crawl = crawl_course(
        session=session,
        base_url=args.url,
        output_dir=output_dir,
        map_folders=not args.no_map_folders,
        delay=args.delay,
    )

    total_size = sum(f.size_bytes or 0 for f in crawl.files)
    print(
        f"\nFeltérképezés kész: {len(crawl.visited_pages)} oldal/könyvtár, "
        f"{len(crawl.files)} fájl, becsült összméret: {human_size(total_size)}, "
        f"{len(crawl.external_links)} külső link, {len(crawl.errors)} hiba.",
        flush=True,
    )

    if args.dry_run:
        write_reports(crawl, output_dir)
        print(f"Jelentés elmentve ide: {output_dir / 'TARTALOMJEGYZEK.md'}", flush=True)
        return 0

    print("\nLetöltés indítása...", flush=True)
    download_files(session=session, crawl=crawl, delay=args.delay)
    write_reports(crawl, output_dir)

    ok_count = sum(1 for f in crawl.files if f.status in ("downloaded", "skipped_existing"))
    fail_count = sum(1 for f in crawl.files if f.status == "failed")
    print(
        f"\nKész! Sikeres: {ok_count}/{len(crawl.files)}, hibás: {fail_count}. "
        f"Tartalomjegyzék: {output_dir / 'TARTALOMJEGYZEK.md'}",
        flush=True,
    )
    return 0 if fail_count == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
