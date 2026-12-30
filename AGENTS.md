# AGENTS.md

## Projekt áttekintés
Ez a projekt egy áramlástan vizsgafelkészítő weboldal és tudásbázis. A fő cél a tananyagok (PDF-ek) kinyerése, strukturálása és kereshető formátumba (Markdown/JSON) alakítása.

## Fő mappák
- `tananyagok/`: Eredeti PDF dokumentumok (előadások, gyakorlatok, vizsgák).
- `extracted/`: A PDF-ekből kinyert Markdown fájlok, kategóriák szerint rendezve (Adminisztráció, Elmélet, Gyakorlat, Vizsga, Fakultatív ZH).
- `data/`: JSON indexek, katalógusok és a tudásbázis részek (`kb_parts/`), amelyeket a webes felület használ.
- `public/figures/`: A dokumentumokból kinyert ábrák és képek.

## Tech Stack és Automatikus Build
- **Adatfeldolgozás & Build:** Python szkriptek a PDF-ek feldolgozéséhez (`python extract_pdfs.py`), a tudásbázis építéséhez (`python bundle_kb.py`) és az offline egylapos weboldal generálásához (`python bundle_single_html.py`).
- **Kliensoldali Webalkalmazás:** Modern SPA HTML5/CSS3/JS, `localStorage` alapú állapotkezeléssel (haladás, Spaced Repetition, Pomodoro streak, vizsgaidőzítő) 0 runtime API/LLM költséggel.

## Build és Karbantartás
A projekt karbantartása Python szkriptekkel történik:
- PDF kinyerés: `python extract_pdfs.py`
- Tudásbázis építés: `python bundle_kb.py` (ez generálja a `data/` mappában lévő JSON fájlokat).
- Webes csomagolás: `python bundle_single_html.py`
- Szerver indítása: `./start_server.sh` (vagy `python3 -m http.server 8000`)

## Agent Protokoll és Kötelező Eljárás (Session Instructions)
Minden AI agent (ügynök) számára **kötelező** az alábbi protokoll betartása minden session / feladat indításakor és lezárásakor:

1. **Session Indítása (Olvasási Fázis):**
   - Minden új session elején az ügynöknek kötelessége átolvasni az alábbi két dokumentumot:
     - `AGENTS.md` (ez a fájl): A projekt architektúra, fő mappák, tech stack és szabályok ismeretéhez.
     - `project_work_log.md`: Az eddigi fejlesztési fázisok, elvégzett feladatok és a jelenlegi projektállapot áttekintéséhez.

2. **Token- és Erőforrás-takarékosság (Kritikus!):**
   - **Minimális kontextus:** Mivel a felhasználó limitált ingyenes Gemini API-t használ, az ügynöknek rendkívül takarékosan kell bánnia a tokenekkel.
   - Ne tölts be feleslegesen nagy fájlokat, teljes PDF-eket vagy hosszú kódrészleteket a kontextusba, hacsak az feltétlenül szükséges.
   - Használj célzott keresést (`grep`, `glob` vagy specifikus `read` tartományok) a teljes fájlok olvasása helyett. Legyél tömör, lényegretörő és hatékony a válaszokban is.

3. **Munka Közbeni Frissítés (Naplózási Fázis):**
   - Bármilyen új funkció hozzáadása, hiba javítása, szerverfuttatás vagy struktúra-módosítás után az ügynök köteles naplózni a változásokat a `project_work_log.md` fájl megfelelő szakaszában.
   - Ha egy új fázis vagy nagyobb feladat zárul le, a munkalapot frissíteni kell a részletekkel, hogy a következő ügynök pontos képet kapjon a haladásról.
