# Project Log

## [2026-12-30] .nojekyll hozzáadása a GitHub Pages build hibájának javítására
- **Done:** Létrehozásra került a `.nojekyll` fájl a gyökérben, hogy a GitHub Pages statikus oldalként (Jekyll feldolgozás nélkül) szolgálja ki a repót. Újraindult az építés.
- **Files:** `.nojekyll`, `LOG.md`.
- **Verification:** GitHub Pages build újrakezdődött (`building`).
- **Open / Next:** Build sikeres lefutásának ellenőrzése.

## [2026-12-30] GitHub Pages Aktíválás és Publikus Repó Beállítás
- **Done:** A repó nyilvánossá (`public`) lett téve, és a GitHub Pages aktiválva lett a `main` ág gyökeréből (`/`). Az oldal elérhető a `https://hoangellert.github.io/aramlastan-vizsgakeszito/` címen.
- **Files:** `LOG.md`, `project_work_log.md`.
- **Verification:** GitHub REST API sikeres válasz (`status: building`, URL aktív).
- **Open / Next:** Weboldal online működésének ellenőrzése.

## [2026-12-30] UI/UX Frissítések, Pomodoro Widget, 120 perces Vizsgaszimulátor és GitHub Pages Frissítés
- **Done:** Áthelyezésre került a Pomodoro widget a jobb felső sarokba okos lenyíló beállításokkal; az írásbeli vizsgaszimulátor időzítője 120 percesre frissült; a Pareto tréning kapott valószínűségeket és közvetlen PDF minta vizsga hivatkozásokat; újragenerálva az offline SPA (`aramlastan_vizsgakeszito.html`).
- **Files:** `index.html`, `app.js`, `styles.css`, `data/pareto_data.js`, `aramlastan_vizsgakeszito.html`, `project_work_log.md`, `LOG.md`.
- **Verification:** `python3 bundle_single_html.py` sikeres build.
- **Open / Next:** GitHub Pages frissítés szinkronizálása.

## [2026-12-30] Ábrák Auditálása és Tisztítása
- **Done:** Minden vizsgatétel (17 tétel, 46 ábra) vizuálisan ellenőrizve és auditálva lett. 22 db hibás, fekete vagy nem szakmai ábra (pl. Carnot-lábjegyzet, webes GIF, hibás PDF-kinyerések) eltávolítva a tudásbázisból (`data/kb_parts/part_*.json`, `data/topics_kb.json`). Újragenerálva az offline SPA (`aramlastan_vizsgakeszito.html`). Szerver leállítva.
- **Files:** `data/kb_parts/part_*.json`, `data/topics_kb.json`, `data/kb_bundle.js`, `aramlastan_vizsgakeszito.html`, `project_work_log.md`.
- **Verification:** `python3 bundle_kb.py && python3 bundle_single_html.py` passed successfully.
- **Open / Next:** További hiányzó ábrák (pl. 16. tétel Moody-diagram) pótlása a jövőben.
