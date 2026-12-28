#!/usr/bin/env python3
"""
Áramlástan PDF szöveg- és ábrakinyerő szkript (PyMuPDF / fitz).

- A ./tananyagok alatti összes PDF-ből kinyeri a szöveget oldalszámozva
  tiszta Markdown (.md) fájlokba a ./extracted mappába (mappastruktúrát megőrizve).
- A PDF-ekben található ábrákat/képeket PNG formátumba menti a ./public/figures mappába.
- Elkészíti az összefoglaló ./catalog.json fájlt, és jelzi a valószínűleg
  szkennelt (kevés kinyerhető szöveggel rendelkező) PDF-eket.
"""

from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from pathlib import Path

import fitz  # PyMuPDF

INPUT_DIR = Path("tananyagok")
EXTRACTED_DIR = Path("extracted")
FIGURES_DIR = Path("public") / "figures"
CATALOG_PATH = Path("catalog.json")

# Minimum képméret pixelben (ennél kisebb ikonok/vonalak/pixelek kihagyása)
MIN_IMAGE_WIDTH = 32
MIN_IMAGE_HEIGHT = 32
# Szkennelt PDF gyanú küszöbök
SCANNED_CHARS_PER_PAGE_THRESHOLD = 100
LOW_TEXT_CHARS_PER_PAGE_THRESHOLD = 250


def slugify_filename(text: str) -> str:
    """Biztonságos, ASCII-alapú könyvtárnév generálása a figures mappához."""
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    ascii_text = re.sub(r"[^a-zA-Z0-9._-]+", "_", ascii_text)
    ascii_text = re.sub(r"_+", "_", ascii_text).strip("._-")
    return ascii_text or "doc"


def clean_page_text(raw: str) -> str:
    """Oldalszöveg tisztítása Markdown kimenethez."""
    text = raw.replace("\r\n", "\n").replace("\r", "\n")
    # Felesleges sorvégi szóközök törlése
    lines = [line.rstrip() for line in text.split("\n")]
    cleaned = "\n".join(lines)
    # 3+ egymást követő üres sor összehúzása 2-re
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip()


def save_xref_as_png(doc: fitz.Document, xref: int, dest_path: Path) -> tuple[bool, int, int]:
    """Kép mentése PNG-ként biztonságos színtér-konverzióval."""
    pix = None
    converted = None
    try:
        pix = fitz.Pixmap(doc, xref)
        w, h = pix.width, pix.height
        if w < MIN_IMAGE_WIDTH or h < MIN_IMAGE_HEIGHT:
            return False, w, h

        # CMYK vagy egyéb speciális színtér konvertálása RGB-re
        if pix.n - pix.alpha > 3:
            converted = fitz.Pixmap(fitz.csRGB, pix)
            converted.save(str(dest_path))
        elif pix.colorspace is not None and pix.colorspace.n not in (1, 3):
            converted = fitz.Pixmap(fitz.csRGB, pix)
            converted.save(str(dest_path))
        else:
            pix.save(str(dest_path))
        return True, w, h
    except Exception:
        return False, 0, 0
    finally:
        if converted is not None:
            converted = None
        if pix is not None:
            pix = None


def process_pdf(pdf_path: Path) -> dict:
    rel_path = pdf_path.relative_to(INPUT_DIR)
    rel_dir = rel_path.parent
    stem = pdf_path.stem
    category = str(rel_dir).replace("\\", "/") if str(rel_dir) != "." else ""

    md_path = EXTRACTED_DIR / rel_dir / f"{stem}.md"
    md_path.parent.mkdir(parents=True, exist_ok=True)

    doc_slug = slugify_filename(f"{rel_dir}__{stem}" if category else stem)
    doc_fig_dir = FIGURES_DIR / doc_slug

    doc = fitz.open(str(pdf_path))
    page_count = len(doc)

    total_chars = 0
    total_non_ws_chars = 0
    total_image_refs = 0
    saved_images_count = 0
    saved_xrefs: dict[int, Path] = {}
    pages_with_images = 0

    first_lines: list[str] = []
    md_sections: list[str] = [
        f"# {stem}",
        "",
        f"- **Forrás PDF:** `{rel_path.as_posix()}`",
        f"- **Kategória:** `{category or 'gyökér'}`",
        f"- **Oldalszám:** {page_count}",
        "",
    ]

    for page_idx in range(page_count):
        page_num = page_idx + 1
        page = doc[page_idx]

        raw_text = page.get_text("text") or ""
        cleaned_text = clean_page_text(raw_text)
        total_chars += len(cleaned_text)
        total_non_ws_chars += len(re.sub(r"\s+", "", cleaned_text))

        if len(first_lines) < 5 and cleaned_text:
            for line in cleaned_text.split("\n"):
                s = line.strip()
                if s:
                    first_lines.append(s[:160])
                    if len(first_lines) >= 5:
                        break

        # Képek kinyerése az adott oldalról (xref szerint deduplikálva a fájlon belül)
        page_images = page.get_images(full=True)
        total_image_refs += len(page_images)
        page_fig_links: list[str] = []
        seen_on_page: set[int] = set()
        img_counter = 0

        for img_info in page_images:
            xref = img_info[0]
            if xref in seen_on_page:
                continue
            seen_on_page.add(xref)

            if xref in saved_xrefs:
                fig_path = saved_xrefs[xref]
            else:
                img_counter += 1
                doc_fig_dir.mkdir(parents=True, exist_ok=True)
                fig_filename = f"page_{page_num:03d}_img_{img_counter:02d}.png"
                fig_path = doc_fig_dir / fig_filename
                ok, _, _ = save_xref_as_png(doc, xref, fig_path)
                if not ok:
                    if fig_path.exists():
                        fig_path.unlink(missing_ok=True)
                    img_counter -= 1
                    continue
                saved_xrefs[xref] = fig_path
                saved_images_count += 1

            rel_fig_path = os.path.relpath(fig_path, md_path.parent).replace("\\", "/")
            page_fig_links.append(f"![Ábra – {page_num}. oldal]({rel_fig_path})")

        if page_fig_links:
            pages_with_images += 1

        md_sections.append(f"---")
        md_sections.append("")
        md_sections.append(f"## {page_num}. oldal")
        md_sections.append("")
        if cleaned_text:
            md_sections.append(cleaned_text)
        else:
            md_sections.append("_Nem található kinyerhető szöveg ezen az oldalon._")
        md_sections.append("")

        if page_fig_links:
            md_sections.append("### Ábrák / képek")
            md_sections.append("")
            for link in page_fig_links:
                md_sections.append(link)
                md_sections.append("")

    doc.close()

    # Ha nem maradt mentett kép a mappában, ne hagyjunk üres könyvtárat
    if doc_fig_dir.exists() and not any(doc_fig_dir.iterdir()):
        doc_fig_dir.rmdir()

    md_path.write_text("\n".join(md_sections).rstrip() + "\n", encoding="utf-8")

    chars_per_page = round(total_non_ws_chars / page_count, 1) if page_count > 0 else 0.0

    # Szkennelt PDF detektálás
    if total_non_ws_chars == 0:
        is_scanned = True
        scan_status = "scanned_no_text"
    elif chars_per_page < SCANNED_CHARS_PER_PAGE_THRESHOLD and pages_with_images > 0:
        is_scanned = True
        scan_status = "likely_scanned"
    elif chars_per_page < SCANNED_CHARS_PER_PAGE_THRESHOLD:
        is_scanned = True
        scan_status = "very_low_text"
    elif chars_per_page < LOW_TEXT_CHARS_PER_PAGE_THRESHOLD and saved_images_count > 0:
        is_scanned = False
        scan_status = "low_text_with_images"
    else:
        is_scanned = False
        scan_status = "ok"

    return {
        "filename": pdf_path.name,
        "rel_path": rel_path.as_posix(),
        "md_path": md_path.as_posix(),
        "category": category,
        "size_bytes": pdf_path.stat().st_size,
        "page_count": page_count,
        "char_count": total_chars,
        "non_ws_char_count": total_non_ws_chars,
        "chars_per_page": chars_per_page,
        "image_count": saved_images_count,
        "pages_with_images": pages_with_images,
        "is_scanned": is_scanned,
        "scan_status": scan_status,
        "first_lines": first_lines,
    }


def main() -> int:
    if not INPUT_DIR.exists():
        print(f"Hiba: a bemeneti mappa nem található: {INPUT_DIR}", file=sys.stderr)
        return 1

    EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    pdf_files = sorted(INPUT_DIR.rglob("*.pdf"))
    print(f"Feldolgozandó PDF fájlok száma: {len(pdf_files)}", flush=True)

    entries: list[dict] = []
    errors: list[dict] = []

    for idx, pdf_path in enumerate(pdf_files, start=1):
        try:
            entry = process_pdf(pdf_path)
            entries.append(entry)
            flag = " [SZKENNELT?]" if entry["is_scanned"] else ""
            print(
                f"[{idx}/{len(pdf_files)}] {entry['rel_path']} "
                f"({entry['page_count']} old., {entry['non_ws_char_count']} kar., "
                f"{entry['image_count']} kép){flag}",
                flush=True,
            )
        except Exception as exc:
            errors.append({"file": pdf_path.as_posix(), "error": str(exc)})
            print(f"[{idx}/{len(pdf_files)}] HIBA: {pdf_path} -> {exc}", flush=True)

    scanned = [e for e in entries if e["is_scanned"]]
    low_text = [e for e in entries if e["scan_status"] == "low_text_with_images"]

    catalog = {
        "summary": {
            "total_pdfs": len(entries),
            "total_pages": sum(e["page_count"] for e in entries),
            "total_chars": sum(e["char_count"] for e in entries),
            "total_non_ws_chars": sum(e["non_ws_char_count"] for e in entries),
            "total_images_saved": sum(e["image_count"] for e in entries),
            "scanned_or_very_low_text_count": len(scanned),
            "low_text_with_images_count": len(low_text),
            "error_count": len(errors),
        },
        "scanned_files": [
            {
                "rel_path": e["rel_path"],
                "page_count": e["page_count"],
                "chars_per_page": e["chars_per_page"],
                "image_count": e["image_count"],
                "scan_status": e["scan_status"],
            }
            for e in scanned
        ],
        "low_text_files": [
            {
                "rel_path": e["rel_path"],
                "page_count": e["page_count"],
                "chars_per_page": e["chars_per_page"],
                "image_count": e["image_count"],
                "scan_status": e["scan_status"],
            }
            for e in low_text
        ],
        "files": entries,
        "errors": errors,
    }

    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n--- Összegzés ---")
    print(f"Feldolgozott PDF-ek: {catalog['summary']['total_pdfs']}")
    print(f"Összes oldal: {catalog['summary']['total_pages']}")
    print(f"Összes kinyert karakter (szóköz nélkül): {catalog['summary']['total_non_ws_chars']:,}")
    print(f"Mentett PNG képek: {catalog['summary']['total_images_saved']}")
    print(f"Szkennelt / nagyon kevés szövegű PDF-ek: {len(scanned)}")
    print(f"Kevés szövegű, képes PDF-ek (figyelemre méltó): {len(low_text)}")
    print(f"Hibák: {len(errors)}")
    print(f"Katalógus elmentve: {CATALOG_PATH}")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
