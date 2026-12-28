#!/usr/bin/env python3
"""
Összeállít 4 kicsi, célzott kontextus-csomagot (data/packets/part_1..4.md)
a 17 hivatalos szóbeli tételhez a data/topics_map.json alapján,
hogy a subagentek minimális tokennel tudják kinyerni a vizsgakész JSON tudásbázist.

Emellett legenerálja a data/exams_catalog.json fájlt a weboldalhoz.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

EXTRACTED_DIR = Path("extracted")
DATA_DIR = Path("data")
PACKETS_DIR = DATA_DIR / "packets"

PAGE_SPLIT_RE = re.compile(r"^##\s+(\d+)\.\s+oldal\s*$", re.MULTILINE)
IMG_REF_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")

PARTS = [
    (1, [1, 2, 3, 4]),
    (2, [5, 6, 7, 8]),
    (3, [9, 10, 11, 12, 13]),
    (4, [14, 15, 16, 17]),
]


def load_pages(rel_md: str) -> dict[int, dict]:
    p = EXTRACTED_DIR / rel_md
    if not p.exists():
        return {}
    content = p.read_text(encoding="utf-8")
    parts = PAGE_SPLIT_RE.split(content)
    out: dict[int, dict] = {}
    for i in range(1, len(parts), 2):
        pnum = int(parts[i])
        body = parts[i + 1]
        raw_imgs = IMG_REF_RE.findall(body)
        # Relatív útvonal átalakítása projekt-gyökérhez (public/figures/...)
        norm_imgs: list[str] = []
        for img in raw_imgs:
            abs_img = (p.parent / img).resolve()
            try:
                rel_img = abs_img.relative_to(Path.cwd().resolve()).as_posix()
                norm_imgs.append(rel_img)
            except ValueError:
                pass
        text_only = re.sub(r"###\s+Ábrák\s*/\s*képek[\s\S]*$", "", body).strip()
        text_only = text_only.replace("_Nem található kinyerhető szöveg ezen az oldalon._", "").strip()
        text_only = re.sub(r"\n?---\s*$", "", text_only).strip()
        # Hosszabb oldalakat ésszerűen vágjuk, hogy ne fújjuk fel a packetet
        out[pnum] = {
            "text": text_only[:1800],
            "images": norm_imgs[:4],
        }
    return out


def main() -> int:
    topics_map = json.loads((DATA_DIR / "topics_map.json").read_text(encoding="utf-8"))
    topics_by_id = {t["id"]: t for t in topics_map["topics"]}

    PACKETS_DIR.mkdir(parents=True, exist_ok=True)
    md_cache: dict[str, dict[int, dict]] = {}

    for part_idx, tids in PARTS:
        lines: list[str] = [f"# Áramlástan tételek kivonatoló csomag – {part_idx}. rész ({tids})", ""]
        for tid in tids:
            t = topics_by_id[tid]
            lines.append(f"## {t['id']}. tétel: {t['title']}")
            lines.append(f"- **Kötelező levezetés:** {'IGEN' if t['requires_derivation'] else 'nem'}")
            lines.append(f"- **Vizsgagyakoriság:** {t['exam_doc_hits']}/31 vizsgasor, {t['fakzh_doc_hits']}/25 fakZH")
            lines.append(f"- **Hivatalos kérdés:** {t['prompt']}")
            lines.append("")

            # Top 5 előadás-oldal + top 2 jegyzet + top 2 gyakorlat
            chosen_sources = (
                t["sources"]["lectures"][:5]
                + t["sources"]["notes"][:2]
                + t["sources"]["practice_sheets"][:2]
            )
            lines.append("### Releváns kivonatok")
            for src in chosen_sources:
                rel_md = src["file"]
                pnum = src["page"]
                if rel_md not in md_cache:
                    md_cache[rel_md] = load_pages(rel_md)
                pinfo = md_cache[rel_md].get(pnum)
                if not pinfo:
                    continue
                lines.append(f"#### Forrás: `{rel_md}` – {pnum}. oldal")
                if pinfo["text"]:
                    lines.append(pinfo["text"])
                else:
                    lines.append("_(szövegmentes / képalapú dia)_")
                if pinfo["images"]:
                    lines.append("Képek: " + ", ".join(f"`{im}`" for im in pinfo["images"]))
                lines.append("")
            lines.append("---")
            lines.append("")

        out_path = PACKETS_DIR / f"part_{part_idx}.md"
        out_path.write_text("\n".join(lines), encoding="utf-8")
        print(f"Írva: {out_path} ({out_path.stat().st_size // 1024} KB)")

    # exams_catalog.json a weboldalhoz
    exam_analysis = json.loads((DATA_DIR / "exam_analysis.json").read_text(encoding="utf-8"))
    catalog_items = []
    for kind, docs in (("vizsga", exam_analysis["past_exams"]), ("fakzh", exam_analysis["fakzh"])):
        for d in docs:
            pdf_rel = "tananyagok/" + d["file"][:-3] + ".pdf"
            title = Path(d["file"]).stem.replace("_", " ")
            catalog_items.append(
                {
                    "kind": kind,
                    "title": title,
                    "year": d["year"],
                    "pages": d["pages"],
                    "images": d["images"],
                    "pdf_path": pdf_rel,
                    "md_path": "extracted/" + d["file"],
                    "topic_ids": d["topic_ids"],
                }
            )
    catalog_items.sort(key=lambda x: (x["year"], x["title"]), reverse=True)

    (DATA_DIR / "exams_catalog.json").write_text(
        json.dumps(
            {
                "summary": exam_analysis["summary"],
                "topic_ranking": exam_analysis["topic_frequency_ranking"],
                "items": catalog_items,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Írva: data/exams_catalog.json ({len(catalog_items)} vizsga/fakZH)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
