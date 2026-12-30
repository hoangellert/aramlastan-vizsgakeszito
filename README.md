# BME Áramlástan Vizsgafelkészítő & Tudásbázis

Ez a projekt a **Budapesti Műszaki és Gazdaságtudományi Egyetem (BME)** Áramlástan tantárgyának interaktív vizsgafelkészítő weboldala és tudásbázisa. Segít a hallgatóknak a hatékony felkészülésben elméleti tesztekkel, gyakorlati feladatokkal, írásbeli vizsgaszimulátorral, Pomodoro időzítővel és 80/20 Pareto tréninggel.

---

## 🚀 Hogyan futtathatod helyben (Windows rendszeren)?

A weboldal kétféle módon is futtatható a gépeden: **egyszerű offline fájlként** vagy **helyi webszerverről**.

### 1. Módszer: Egyszerű offline futtatás (Bármiféle telepítés nélkül)
Ha csak gyorsan át szeretnéd böngészni a tananyagot és a teszteket:
1. Töltsd le a repót ZIP-ként a **"Code" -> "Download ZIP"** gombra kattintva, majd csomagold ki.
2. Nyisd meg a kicsomagolt mappát.
3. Keresd meg a **`aramlastan_vizsgakeszito.html`** nevű egylapos, önálló (standalone) webalkalmazást.
4. Kattints rá duplán, és nyisd meg bármilyen modern böngészőben (Chrome, Edge, Firefox).

---

### 2. Módszer: Teljes verzió futtatása helyi webszerverről (Fejlesztőknek / Teljes SPA módban)
Ha a teljes, moduláris webalkalmazást (`index.html`) szeretnéd futtatni helyi kiszolgálóról:

#### Előfeltételek Windows alatt:
* Telepített **Python 3** (a legtöbb Windows környezetben vagy a Microsoft Store-ból könnyen elérhető).

#### Lépések:
1. Töltsd le vagy klónozd a repository-t a gépedre:
   ```bash
   git clone https://github.com/hoangellert/aramlastan-vizsgakeszito.git
   ```
2. Nyisd meg a parancssort (`cmd` vagy PowerShell) a projekt mappájában.
3. Indíts el egy egyszerű beépített Python webszervert az alábbi paranccsal:
   ```bash
   python -m http.server 8000
   ```
4. Nyisd meg a böngésződet, és írd be az alábbi címet:
   ```text
   http://localhost:8000
   ```

---

## 🛠️ Főbb Funkciók
- **Interaktív Tudásbázis:** Adminisztráció, Elmélet, Gyakorlat, Vizsga és Fakultatív ZH anyagok.
- **Írásbeli Vizsgaszimulátor:** 120 perces hivatalos vizsgaidőzítővel és valósághű feladatokkal.
- **80/20 Pareto Tréning:** Fókuszban a legfontosabb vizsgakérdések valószínűségi súlyozással.
- **Pomodoro Időzítő:** Beépített tanulási ritmuskezelő és haladáskövetés (`localStorage` alapú mentéssel).

---

## 📄 Licenc és Felelősségvállalás
Ez a projekt oktatási és vizsgafelkészülési céllal készült BME hallgatók számára.
