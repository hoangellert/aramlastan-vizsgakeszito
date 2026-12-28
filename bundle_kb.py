#!/usr/bin/env python3
"""
Összefűzi a 4 subagent által készített JSON részfájlt (data/kb_parts/part_1..4.json)
a data/exams_catalog.json fájllal, ellenőrzi az ábrák létezését, és legenerálja:
- data/topics_kb.json
- data/kb_bundle.js (file:// és http:// módban is működőképes weboldal-csomag)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

DATA_DIR = Path("data")
PARTS_DIR = DATA_DIR / "kb_parts"


def main() -> int:
    topics: list[dict] = []
    missing_parts: list[str] = []
    for idx in (1, 2, 3, 4):
        p = PARTS_DIR / f"part_{idx}.json"
        if not p.exists():
            missing_parts.append(str(p))
            continue
        chunk = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(chunk, list):
            print(f"Hiba: {p} nem JSON lista!", file=sys.stderr)
            return 1
        topics.extend(chunk)

    if missing_parts:
        print(f"Hiányzó részfájlok: {missing_parts}", file=sys.stderr)
        return 1

    topics.sort(key=lambda x: x["id"])

    # Csak létező ábraútvonalak megtartása
    removed_imgs = 0
    for t in topics:
        valid_figs = []
        for fig in t.get("figures", []):
            fp = Path(fig.get("path", ""))
            if fp.is_file():
                valid_figs.append(fig)
            else:
                removed_imgs += 1
        t["figures"] = valid_figs

    exams = json.loads((DATA_DIR / "exams_catalog.json").read_text(encoding="utf-8"))

    bundle = {
        "generated_at": "2026-12-26",
        "topics": topics,
        "exams": exams,
    }

    (DATA_DIR / "topics_kb.json").write_text(
        json.dumps(topics, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (DATA_DIR / "kb_bundle.js").write_text(
        "window.ARAMLASTAN_KB = " + json.dumps(bundle, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    print(
        f"Bundle kész! Tételek: {len(topics)} (ID-k: {[t['id'] for t in topics]}), "
        f"vizsgasor/fakZH: {len(exams.get('items', []))}, "
        f"kiszűrt nem létező képhivatkozások: {removed_imgs}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
