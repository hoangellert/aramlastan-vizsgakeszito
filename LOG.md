# Project Log

## [2026-12-30] Ábrák Auditálása és Tisztítása
- **Done:** Minden vizsgatétel (17 tétel, 46 ábra) vizuálisan ellenőrizve és auditálva lett. 22 db hibás, fekete vagy nem szakmai ábra (pl. Carnot-lábjegyzet, webes GIF, hibás PDF-kinyerések) eltávolítva a tudásbázisból (`data/kb_parts/part_*.json`, `data/topics_kb.json`). Újragenerálva az offline SPA (`aramlastan_vizsgakeszito.html`). Szerver leállítva.
- **Files:** `data/kb_parts/part_*.json`, `data/topics_kb.json`, `data/kb_bundle.js`, `aramlastan_vizsgakeszito.html`, `project_work_log.md`.
- **Verification:** `python3 bundle_kb.py && python3 bundle_single_html.py` passed successfully.
- **Open / Next:** További hiányzó ábrák (pl. 16. tétel Moody-diagram) pótlása a jövőben.
