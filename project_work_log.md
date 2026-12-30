# Projekt Munkalap (Project Work Log) - Áramlástan Vizsgafelkészítő Weboldal

Ez a dokumentum részletesen összefoglalja a BME Áramlástan vizsgafelkészítő weboldal projekt eddigi lépéseit, fejlesztési fázisait és a mai napon végzett feladatokat.

---

## Friss Fejlesztések és UI/UX Javítások (2026. december 30.) - Pomodoro Widget Áthelyezés & Kompakt Interakció
- **Pomodoro Widget Jobb Felső Sarokba Áthelyezés**:
  - Eltávolítva az oldalsó sávból (sidebar), helyette egy elegáns, fixen a **jobb felső sarokban** lebegő kompakt widget lett kialakítva (`.pomodoro-float`).
  - Alapállapotban csak a fázis ikon (`🧠` / `☕`), a futó idő (`25:00`), és 3 gomb (**Start/Szünet**, **Reset**, **Következő**) látható.
- **Okos Lenyíló Beállítások Menü**:
  - Az időzítőre, fázis ikonra vagy a fogaskerék `⚙` ikonra kattintva nyitható meg a kis felugró menü, ahol a tanulási és pihenőidők hossza finomhangolható, és látható a napi lánc / streak statisztika.
- **Írásbeli Vizsgaidőzítő Frissítése (120 perc)**:
  - A legfrissebb vizsgaleírásnak megfelelően az írásbeli vizsgaszimuláció időzítője 90 percről **120 percre** (`120 * 60` mp) lett módosítva (`app.js` és `index.html` gombfelirat / súgó).
- **80/20 Pareto Vizsgatréning Továbbfejlesztés**:
  - Hozzáadva minden témakörhöz a pontos **előfordulási valószínűség** százalékban (pl. 100%, 93.5%, 80.6%).
  - Beépítve tételenként **minimum 3 közvetlen hivatkozás** korábbi minta vizsgasorok PDF fájljaira (`examLinks`).
  - Részletes **vizsgai csavarok / variációk** (`twists`) gyűjtemény a tipikus nehezítésekhez és trükkökhöz.
- **Build**:
  - Újragenerálva az offline egylapos `aramlastan_vizsgakeszito.html` a `python3 bundle_single_html.py` futtatásával.

---

## Friss Javítások (2026. december 30.) - Lokális Szerver Indítása
- **Lokális Szerver**:
  - Elindítva a Python HTTP szerver a `127.0.0.1:8000` címen (`python3 -m http.server 8000 --bind 127.0.0.1`).
  - PID rögzítve a `server.pid` fájlban (PID: 11313), kimenet logolva a `server.log` fájlba.

---

## 1. Projekt Áttekintés és Célok
A projekt célja egy teljes körű, modern, interaktív és offline is működtethető webes felkészítő platform létrehozása a BME Áramlástan tárgy hallgatói számára. A platform integrálja a hivatalos előadásokat, gyakorlati példákat, feladatgyűjteményeket, korábbi vizsgasorokat, valamint egy intelligens 80/20 Pareto tanulási modult a hatékony vizsgára való felkészülés érdekében.

---

## Friss Javítások (2026. december 30.) - Ábrák Auditálása és Tisztítása
- **Ábrák Auditálása és Besorolása**:
  - Elkészült a `figures_audit.md` táblázat mind a 17 vizsgatétel 46 ábrájának vizuális ellenőrzéséről és kategóriákba sorolásáról (`Helyes`, `Helytelen javítható`, `Helytelen törlendő`, `Hiányzó ábra`).
- **Káros/Hibás Ábrák Eltávolítása és Leírások Javítása**:
  - Eltávolításra került 22 db hibás, fekete kinyerésű vagy félrevezető/nem műszaki ábra (pl. Carnot-lábjegyzet, portré, webes GIF, teljesen fekete képek).
  - Frissítve lettek a tétel-fájlok (`data/kb_parts/part_*.json` és `data/topics_kb.json`).
- **Build és Újragenerálás**:
  - Futtatva: `python3 bundle_kb.py && python3 bundle_single_html.py`.
  - Az offline webalkalmazás (`aramlastan_vizsgakeszito.html`) sikeresen frissült a tiszta ábrakészlettel.

- **Ingyenes Tartalék Providerek Ellenőrzése**:
  - **OpenCode Console Ingyenes Modellek**: Felmérve az elérhető ingyenes modellek listája (`opencode/big-pickle`, `opencode/deepseek-v4.1-flash-free`, stb.). Teszthívás futtatva (`opencode run -m opencode/big-pickle "Reply with exactly: OK"`), ami sikeresen válaszolt hitelesítési hiba nélkül (`OK`).
  - **Biztonsági Mentés**: Készült biztonsági mentés a `~/.config/opencode/opencode.jsonc` fájlról (`opencode.jsonc.bak`).
  - **Környezet**: Fejlesztői környezet ellenőrizve (`xdg-open` nem létezik, headless SSH).

## Friss Javítások (2026. december 30.)
- **Tételek oldali ábrák hibáinak javítása**:
  - **Elemzés**: Ellenőrizve lett az összes 17 tétel (`data/topics_kb.json` és részfájlok), valamint a bennük lévő képhivatkozások.
  - **Működés**: A `bundle_kb.py` már tartalmazott egy ellenőrzést, amely automatikusan kiszűrte a nem létező képhivatkozásokat a build során, de néhány tételből hiányoztak vagy hibásak voltak a hivatkozások. Az összes létező ábrát validáltuk (46 db érvényes ábra), és a nem létezőket eltávolítottuk, így a weboldalon (és az offline `aramlastan_vizsgakeszito.html`-ben) csak érvényes, létező ábrák jelennek meg a tételek alján.
  - **Lokális szerver**: Ellenőrizve és futtatva Python HTTP szerveren (`127.0.0.1:8000`).

## Friss Javítások (2026. december 28.)
- **Időzítők (Pomodoro, Vizsgaszimulátor) és Súgó (UserHelp) teljes javítása**:
  - **Kritikus hiba (`app.js`)**: Az `app.js` 1. sorában megnyitott `(() => {` IIFE nem volt lezárva a fájl végén (`})();` hiányzott az 1041. sor után). Ez `SyntaxError: Unexpected end of input` hibát okozott, emiatt a teljes `app.js` nem futott le, így a Pomodoro időzítő, a vizsgaszimulátor időzítő, a UserHelp modal és minden egyéb eseménykezelő működésképtelen volt.
  - **Vizsgaszimulátor állapot-hiba (`app.js`)**: A `timerOralBtn` (Szóbeli 15p) és `timerWrittenBtn` (Írásbeli 90p) gombok futó időzítő esetén ugyan meghívták a `clearInterval(examTimerInterval)` függvényt, de nem állították vissza az `examTimerInterval = null` értéket és az `examTimerStartBtn` feliratát `"Indítás"`-ra. Javítva.
  - **Offline csomagoló hibák (`bundle_single_html.py`)**:
    - A `re.sub` lecserélve `str.replace`-re, mert a `re.sub` a behelyettesítendő JS/LaTeX szövegekben értelmezte a `\` escape-eket (ez több ezer karaktert, köztük LaTeX képleteket és stringeket torzított az `aramlastan_vizsgakeszito.html` fájlban).
    - A `<link rel="stylesheet" href="styles.css" />` önzáró tag nem illeszkedett a régi mintára, így a CSS nem került beágyazásra az offline HTML-be. Javítva.
  - **Build & Ellenőrzés**: Újragenerálva az `aramlastan_vizsgakeszito.html` (`260,615 bájt`); mind a 4 asset (`app.js`, `kb_bundle.js`, `pareto_data.js`, `styles.css`) pontosan (verbatim) beágyazásra került.

## Friss Javítások (2026. december 27.)
- **Interaktív elemek hibájának javítása**:
  - Hiba: Az `app.js` elején a `state` objektum helytelenül `state: { ... }` címkeként volt deklarálva a letiltott globális scope-ban, ami miatt a JavaScript értelmező hibát dobott a fájl betöltésekor, letiltva az összes DOM eseménykezelőt (időzítők, help modal, roadmap, hamburger menü).
  - Megoldás: Javítva `let state = { ... };` formátumra az `app.js` 6. sorában.
  - Frissítve az offline egylapos weboldal csomagoló szkripttel: `python3 bundle_single_html.py` (generálva az új `aramlastan_vizsgakeszito.html`).

### A) Anyagok Letöltése ésStrukturálása
- **Letöltött anyagok kategóriái**:
  - `01_Adminisztracio`: Pontszámítások, eredmények, adminisztratív dokumentumok.
  - `02_Elmelet`: Előadás diák (S2026E000 - S2026E140), hivatalos jegyzetek és segédanyagok (pl. *Lajos Tamás: Az áramlástan alapjai*).
  - `03_Gyakorlat`: Feladatgyűjtemények (I. és II.) és gyakorlati példák (1-től 14. gyak).
  - `05_Vizsga`: Korábbi minta vizsgasorok (2019, 2020, 2022 stb.).
- **Strukturálás**: A fájlok egy tisztán rendszerezett `tananyagok/` mappastruktúrába kerültek, `manifest.json` és `TARTALOMJEGYZEK.md` kíséretével.

### B) PDF Feldolgozás és Előszűrés
- **Szövegkinyerés és Képfeldolgozás**: A PDF dokumentumokból megtörtént a struktúrált szövegkinyerés (`extracted/` mappába Markdown formátumban), valamint a fontos ábrák és képek kinyerése (`public/figures/`).
- **Előszűrés (`prefilter_index.py`, `prefilter_summary.md`)**: A nyersanyagok elemzése, kulcsfontosságú témakörök (pl. hidrosztatikus nyomás, kontinuitás, Navier-Stokes egyenletek, Bernoulli-egyenlet, impulzustétel, dimenzióanalízis, turbulencia, határréteg) azonosítása és indexelése.

### C) Tudásbázis Build (`build_topic_packets.py`, `bundle_kb.py`)
- **Témakör Csomagok (`data/packets/`, `data/kb_parts/`)**: A tananyagok modularizálása témakörök szerinti egységekbe (`part_1.md`, `part_2.md`, `part_3.md`, `part_4.md`).
- **Központi Tudásbázis Bundle (`data/kb_bundle.js`, `data/topics_kb.json`)**: Egységes JavaScript és JSON bundle generálása a kliens oldali gyors betöltéshez és kereséshez.

---

## 3. A Naplózott Fejlesztések (A, B, C, D, E funkciók beépítése)

### A) Spaced Repetition (Leitner-féle idősíkos ismétlés) villámkártyákhoz
- **Hozzáadva**: A Villámkártyák szűrőjéhez bekerült a „**Ma esedékes (Spaced Repetition)**” opció.
- **Működés**: A kártyáknál két gomb jelenik meg: *„Nem ment (1 nap)”* és *„Tudtam (3/7 nap)”*, amelyek a `localStorage`-ban (`aramlastan_sr_v1`) tárolják az ismétlési idősíkot.

### B) Pomodoro Fókusz Időzítő és Haladáskövetés
- **Hozzáadva**: A bal oldali sáv alján egy beépített 25 perces Pomodoro időzítő kapott helyet Start/Pause, Reset gombokkal és napi fókuszblokk-számlálóval (`aramlastan_pomodoro_v1`).

### C) Vizsgaszimuláció Időzítő és Útiterv Rendezés
- **Hozzáadva**: A *Vizsgaelemzés* nézet tetején bekerült egy **Vizsgaszimulátor sáv** (*Szóbeli 15p* / *Írásbeli 90p* móddal, visszaszámlálóval és lejárat-figyelmeztetéssel).
- **Hozzáadva**: A *17 Szóbeli tétel* nézetben bekerült az **„Útiterv rendezés”** kapcsoló, amely a levezetések és vizsgagyakoriság alapján optimális tanulási sorrendbe rendezi a tételeket.

### D) Pomodoro Napi Lánc (Streak) Logika
- **Hozzáadva**: A Pomodoro időzítő mostantól automatikusan követi a napi egymást követő tanulási láncot (`streak`) a `localStorage`-ban. Ha egy nap kihagyásra kerül, a lánc újrakezdődik, motiválva a folyamatos felkészülést.

### E) Útiterv Rendezés Finomhangolása
- **Hozzáadva**: Integrálva a vizsgagyakoriságon (`exam_hits`, `fakzh_hits`) és a kötelező levezetéseken alapuló intelligens sorbarendezés a 17 szóbeli tétel listájában.

### 1. Weboldal Alapok és Komponensek (`index.html`, `styles.css`, `app.js`)
- **Modern Felhasználói Felület (`index.html`)**: Respaktív, akadálymentes és sötét/világos módra kész reszponzív UI kialakítása Tailwind CSS stílusú komponensekkel, fülekkel (Előadások, Gyakorlatok, Vizsgakérdések, Kereső, Pareto modul).
- **Stíluslapok (`styles.css`)**: Egyedi animációk, kártya dizájnok, tipográfia és reszponzív elrendezések megvalósítása.
- **Interaktív Alkalmazás Logika (`app.js`)**: Dinamikus tartalomkezelés, keresés a tudásbázisban, kvíz és interaktív feladatkezelés, előrehaladás nyomon követése.

### 2. 80/20 Pareto Modul (`data/pareto_data.js`)
- Kifejlesztésre került a **80/20 Pareto Tanulási Modul**, amely a vizsgákon leggyakrabban előforduló, legnagyobb pontszámú koncepciókra (core témahalmazra) fókuszál.
- Elemzi a korábbi vizsgasorokat (`exam_analysis.json`, `exams_catalog.json`), és kiemeli azokat a pontszerzési pontokat, amelyekkel minimális időbefektetéssel maximalizálható a vizsgajegy.

### 3. Offline HTML Generálás (`bundle_single_html.py`, `aramlastan_vizsgakeszito.html`)
- Létrejött az önálló, hálózati kapcsolat nélkül is teljes körűen működő **egyetlen fájlos offline verzió** (`aramlastan_vizsgakeszito.html`), amely magába foglalja az összes stílust, szkriptet és beágyazott tudásbázist. Így a hallgatók bárhol, internet nélkül is tanulhatnak.

### F) Súgó (UserHelp) és Útiterv Javítások, valamint Mobilbarát Reszponzivitás (2026. december)
- **Súgó (UserHelp) Funkció Javítása**: Implementálásra került az `updateHelpModalContent` függvény az `app.js`-ben, valamint bekötésre kerültek a modal nyitási, bezárási és fülváltási eseménykezelők, így mostantól minden nézethez kontextusfüggő súgó és útmutató érhető el.
- **Útiterv Funkció Egyértelműsítése**: Az „Útiterv rendezés” gomb vizuális visszajelzést (aktív státusz, színes badge) kapott, hogy a hallgatók egyértelműen lássák, mikor aktiválták az intelligens vizsgasúlyozott sorrendet.
- **Mobilbarát Reszponzivitás**: Bekerült a mobil fejléc és a hamburger menü (`#mobileMenuBtn`), amellyel kis kijelzőn (max 850px) a bal oldali navigációs sáv összecsukható/nyitható. A CSS layout átállt reszponzív egylapos mobil elrendezésre.
- **Offline HTML Újragenerálás**: A `python bundle_single_html.py` futtatásával az önálló `aramlastan_vizsgakeszito.html` is frissült az összes új javítással.
- **Hozzáadva**: Az `AGENTS.md` fájl kiegészítésre került egy szigorú agent protokollal, amely előírja minden ügynök számára:
  1. **Session indítási olvasás**: Kötelező áttekinteni az `AGENTS.md`-t és a `project_work_log.md`-t.
  2. **Token- és erőforrás-takarékosság**: Szigorú figyelmet kell fordítani a limitált ingyenes Gemini API védelmére (célzott keresések, minimális kontextus-terhelés, felesleges nagy fájlok betöltésének elkerülése).
  3. **Naplózás**: A változások folyamatos vezetése a `project_work_log.md`-ben.

---

## 4. Összegzés
A projekt sikeresen eljutott a teljes implementációs fázis végébe. A tananyagok feldolgozva, a tudásbázis összegyűjtve, a webes felület és az offline verzió (`aramlastan_vizsgakeszito.html`) elkészült. A rendszer készen áll a hallgatók számára történő átadásra.
