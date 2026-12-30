window.ARAMLASTAN_PARETO = {
  thresholdNote: "A pontszám-kategóriák a korábbi vizsgasorok tipikus ponteloszlása (medián) alapján becsültek. A cél a maximális pont/idő arány.",
  scoreMap: [
    { level: 1, label: "Könnyű, sokpont", share: 30, cumulative: 30, note: "Hidrosztatika + kötelező levezetések magja" },
    { level: 2, label: "Könnyű, kevéspont", share: 15, cumulative: 45, note: "Alapfogalmak, kontinuitás, gyors számítások" },
    { level: 3, label: "Közepes, sokpont", share: 35, cumulative: 80, note: "Veszteséges Bernoulli, Moody, impulzustétel" },
    { level: 4, label: "Közepes, kevéspont", share: 8, cumulative: 88, note: "Borda-Carnot, helyi veszteségek" },
    { level: 5, label: "Nehéz, sokpont", share: 8, cumulative: 96, note: "Légcsavar/Betz, aerodinamika összetett" },
    { level: 6, label: "Nehéz, kevéspont", share: 4, cumulative: 100, note: "Határréteg, örvénytételek, hasonlóság" }
  ],
  groups: [
    {
      priority: 1,
      title: "Könnyű, sokpont (legjobb pont/idő arány)",
      badge: "P1",
      tasks: [
        {
          id: "hydro-force",
          title: "Hidrosztatikus erő és támadópont sík felületre",
          freq: "100% előfordulás (31/31 vizsgasor, 25/25 fakZH)",
          topicId: 5,
          formulasMemory: [
            "Hidrosztatikus nyomáseloszlás: $p(h) = p_0 + \\rho g h$",
            "Folyadék által kifejtett erő sík felületre: $F = p_S \\cdot A = (p_0 + \\rho g h_S) A$"
          ],
          formulasSheet: [
            "Támadópont távolsága a felszín és a sík metszésvonalától: $y_D = y_S + \\frac{I_{xS}}{y_S \\cdot A}$",
            "Másodrendű nyomatékok ($I_{xS}$): téglalap $\\frac{b H^3}{12}$, kör $\\frac{d^4 \\pi}{64}$"
          ],
          recipe: [
            "Válaszd ki a koordináta-rendszert: $y$ tengely a sík felület mentén, origó a szabad felszín (vagy annak meghosszabbítása) szintjén.",
            "Határozd meg a súlypont ($S$) $h_S$ mélységét és az $A$ területet.",
            "Számítsd ki az eredő erőt a súlyponti nyomással: $F = \\rho g h_S A$ (ha mindkét oldalon $p_0$ hat, $p_0$ kiesik!).",
            "Határozd meg a másodrendű nyomatékot ($I_{xS}$) a segédlapról, majd számold a támadópontot ($y_D$)."
          ],
          pitfalls: [
            "Előjel- és origóhiba: $y_S$-t a sík mentén kell mérni a felszínig, nem függőlegesen ($h_S = y_S \\sin\\alpha$).",
            "Légköri nyomás ($p_0$): ha a túloldalon is levegő van, csak a túlnyomással ($\\rho g h_S$) számolj.",
            "Támadópont vs. súlypont: a támadópont mindig mélyebben van, mint a súlypont ($y_D > y_S$)."
          ],
          examLinks: [
            { title: "2026.01.08 Minta vizsgasor (1. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260108.pdf" },
            { title: "2025.12.18 Minta vizsgasor (1. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2025/vzh_BMEGEÁTARAM_20251218.pdf" },
            { title: "2023.01.19 Minta vizsgasor (1. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2023/vzh_BMEGEÁTARAM_20230119.pdf" },
            { title: "2022.06.16 Minta vizsgasor (1. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2022/vzh_BMEGEÁTARAM_20220616.pdf" }
          ],
          twists: [
            "<strong>Ferde fal + kétoldalas nyomáskülönbség:</strong> A fal egyik oldalán víz, a másikon olaj vagy eltérő magasságú folyadék van, így $p_0$ nem esik ki teljesen.",
            "<strong>Háromszög vagy trapéz alakú zsilip:</strong> A súlypont és a másodrendű nyomaték ($I_{xS}$) eltér a téglalaptól (pl. háromszögnél $I_{xS} = b H^3 / 36$).",
            "<strong>Forgástengelyes / nyomatéki egyensúly:</strong> Nemcsak a támadópontot kérik, hanem a zsilipajtó nyitásához szükséges forgatónyomatékot is egy csuklóra nézve."
          ],
          example: {
            prompt: "Egy $b = 2\\,\\text{m}$ széles, $H = 3\\,\\text{m}$ magas függőleges téglalap alakú zsilipajtót víz ($\\rho = 1000\\,\\text{kg/m}^3$) támaszt egyik oldalról, a túloldalon légköri nyomás van. Számítsd ki a víznyomásból származó erőt és annak mélységét ($g = 9{,}81\\,\\text{m/s}^2$)!",
            steps: [
              "Terület: $A = b H = 2 \\cdot 3 = 6\\,\\text{m}^2$.",
              "Súlypont mélysége: $h_S = y_S = H/2 = 1{,}5\\,\\text{m}$.",
              "Eredő erő: $F = \\rho g h_S A = 1000 \\cdot 9{,}81 \\cdot 1{,}5 \\cdot 6 = 88\\,290\\,\\text{N} \\approx 88{,}3\\,\\text{kN}$.",
              "Másodrendű nyomaték: $I_{xS} = \\frac{b H^3}{12} = \\frac{2 \\cdot 27}{12} = 4{,}5\\,\\text{m}^4$.",
              "Támadópont: $y_D = 1{,}5 + \\frac{4{,}5}{1{,}5 \\cdot 6} = 1{,}5 + 0{,}5 = 2{,}0\\,\\text{m}$ (azaz $\\frac{2}{3}H$)."
            ]
          },
          practice: {
            prompt: "Egy $b = 1{,}5\\,\\text{m}$ széles, $L = 4\\,\\text{m}$ hosszú, a vízszintessel $\\alpha = 30^\\circ$-os szöget bezáró sík lemez felső éle pontosan a vízszínen van ($\\rho = 1000\\,\\text{kg/m}^3$, $g = 9{,}81\\,\\text{m/s}^2$). Számítsd ki a hidrosztatikus erő nagyságát és a támadópont felszín menti távolságát ($y_D$)!",
            hint: "Használd a $h_S = y_S \\sin 30^\\circ$ összefüggést.",
            checkSolution: "Megoldás ellenőrzése: $A = 6\\,\\text{m}^2$, $y_S = 2\\,\\text{m}$, $h_S = 1\\,\\text{m}$, $F = 1000 \\cdot 9{,}81 \\cdot 1 \\cdot 6 = 58{,}86\\,\\text{kN}$. $I_{xS} = 1{,}5 \\cdot 4^3 / 12 = 8\\,\\text{m}^4$, így $y_D = 2 + 8/(2 \\cdot 6) = 2{,}67\\,\\text{m}$."
          }
        }
      ],
      flashQuiz: [
        { q: "Hogyan írjuk fel a hidrosztatikus nyomást $h$ mélységben?", a: "$p(h) = p_0 + \\rho g h$" },
        { q: "Mikor hagyható el a $p_0$ az erőszámításból?", a: "Ha a fal mindkét oldalán ugyanaz a $p_0$ légköri nyomás hat." },
        { q: "Melyik van mélyebben: a súlypont ($S$) vagy a támadópont ($D$)?", a: "Mindig a támadópont ($D$)." }
      ]
    },
    {
      priority: 2,
      title: "Könnyű, kevéspont (gyors, biztos pontok)",
      badge: "P2",
      tasks: [
        {
          id: "continuity",
          title: "Kontinuitás (térfogat- és tömegáram) alapfeladatok",
          freq: "100% előfordulás (31/31 vizsgasor, 24/25 fakZH)",
          topicId: 3,
          formulasMemory: [
            "Térfogatáram: $Q = v \\cdot A$ ($\\text{m}^3/\\text{s}$)",
            "Tömegáram: $\\dot{m} = \\rho v A$ ($\\text{kg/s}$)",
            "Összenyomhatatlan stacioner áramlás: $v_1 A_1 = v_2 A_2$"
          ],
          formulasSheet: [
            "Körkeresztmetszet: $A = \\frac{d^2 \\pi}{4}$"
          ],
          recipe: [
            "Jelöld ki a bemenő (1) és kimenő (2) keresztmetszeteket.",
            "Ellenőrizd, hogy összenyomhatatlan-e a közeg ($\\rho_1 = \\rho_2$).",
            "Írd fel a $\\dot{m}_1 = \\dot{m}_2$ (vagy $Q_1 = Q_2$) egyenletet.",
            "Fejezd ki az ismeretlen sebességet vagy átmérőt ($v_2 = v_1 (d_1/d_2)^2$)."
          ],
          pitfalls: [
            "Átmérő vs. sugár összekeverése a területképletben ($d^2\\pi/4$ vs. $r^2\\pi$).",
            "Mértékegységek: $d$ gyakran $\\text{mm}$-ben, $Q$ pedig $\\text{l/s}$-ben vagy $\\text{m}^3/\\text{h}$-ban van megadva."
          ],
          examLinks: [
            { title: "2026.06.04 Minta vizsgasor (2. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260604.pdf" },
            { title: "2025.12.18 Minta vizsgasor (2. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2025/vzh_BMEGEÁTARAM_20251218.pdf" },
            { title: "2023.01.12 Minta vizsgasor (2. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2023/vzh_BMEGEÁTARAM_20230112.pdf" },
            { title: "2022.01.06 Minta vizsgasor (2. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2022/vzh_BMEGEÁTARAM_20220106.pdf" }
          ],
          twists: [
            "<strong>Elágazó csőrendszer:</strong> Egy főcső ágakra bomlik ($Q_{\\text{be}} = Q_1 + Q_2 + Q_3$), ahol a tömeg- vagy térfogatáramokat össze kell összegezni.",
            "<strong>Összenyomható gázáramlás:</strong> Nagy sebességnél vagy gázoknál a sűrűségváltozást is figyelembe kell venni: $\\rho_1 v_1 A_1 = \\rho_2 v_2 A_2$.",
            "<strong>Körkeresztmetszettől eltérő alakzat:</strong> Gyűrűkeresztmetszet (cső a csőben) vagy téglalap alakú csatorna területének számítása."
          ],
          example: {
            prompt: "Egy $d_1 = 100\\,\\text{mm}$ átmérőjű cső $d_2 = 50\\,\\text{mm}$-re szűkül. Ha $v_1 = 1{,}5\\,\\text{m/s}$, mekkora a $v_2$ sebesség és a $Q$ térfogatáram?",
            steps: [
              "Sebességarány: $v_2 = v_1 \\left(\\frac{d_1}{d_2}\\right)^2 = 1{,}5 \\cdot 2^2 = 6{,}0\\,\\text{m/s}$.",
              "Térfogatáram: $Q = v_1 \\frac{d_1^2 \\pi}{4} = 1{,}5 \\cdot \\frac{0{,}1^2 \\pi}{4} \\approx 0{,}01178\\,\\text{m}^3/\\text{s} = 11{,}78\\,\\text{l/s}$."
            ]
          },
          practice: {
            prompt: "Egy csőben $Q = 20\\,\\text{l/s}$ víz áramlik. Mekkora a maximális sebesség, ha a cső átmérője $d = 80\\,\\text{mm}$?",
            hint: "Váltsd át: $20\\,\\text{l/s} = 0{,}02\\,\\text{m}^3/\\text{s}$ és $d = 0{,}08\\,\\text{m}$.",
            checkSolution: "Megoldás ellenőrzése: $A = 0{,}08^2 \\pi / 4 \\approx 5{,}0265 \\cdot 10^{-3}\\,\\text{m}^2$, így $v = Q / A \\approx 3{,}98\\,\\text{m/s}$."
          }
        }
      ],
      flashQuiz: [
        { q: "Ha a csőátmérő a felére csökken, hányszorosára nő a sebesség?", a: "A négyszeresére ($v \\propto 1/d^2$)." },
        { q: "Hány $\\text{m}^3/\\text{s}$ az $1\\,\\text{l/s}$?", a: "$10^{-3}\\,\\text{m}^3/\\text{s}$." },
        { q: "Mi a tömegáram definíciója stacioner esetben?", a: "$\\dot{m} = \\rho v A$." }
      ]
    },
    {
      priority: 3,
      title: "Közepes, sokpont (a 80%-os jegy kulcsa)",
      badge: "P3",
      tasks: [
        {
          id: "bernoulli-loss",
          title: "Kibővített (veszteséges) Bernoulli-egyenlet csőhálózatban",
          freq: "93.5% előfordulás (29/31 vizsgasor, 15/25 fakZH)",
          topicId: 15,
          formulasMemory: [
            "Veszteséges Bernoulli: $p_1 + \\frac{\\rho}{2}v_1^2 + \\rho g z_1 = p_2 + \\frac{\\rho}{2}v_2^2 + \\rho g z_2 + \\Delta p_{v}$",
            "Csősúrlódási veszteség: $\\Delta p_s = \\lambda \\frac{L}{d} \\frac{\\rho}{2} v^2$",
            "Helyi veszteség: $\\Delta p_h = \\zeta \\frac{\\rho}{2} v^2$"
          ],
          formulasSheet: [
            "Reynolds-szám: $\\text{Re} = \\frac{v d}{\\nu}$",
            "Moody-diagram / Colebrook-White / Blasius ($\\lambda$)"
          ],
          recipe: [
            "Jelölj ki két pontot (1 és 2) ott, ahol ismert a nyomás és a sebesség (pl. nyitott tartályfelszínek: $v \\approx 0$, $p = p_0$).",
            "Írd fel a $z$ szintkülönbséget és a sebességeket kontinuitásból.",
            "Összegezd a veszteségeket: $\\Delta p_v = \\left(\\sum \\lambda \\frac{L}{d} + \\sum \\zeta\\right) \\frac{\\rho}{2} v^2$.",
            "Ha van szivattyú/ventilátor, add hozzá a $\\Delta p_{\\text{sz}}$ tagot a bal (1-es) oldalhoz."
          ],
          pitfalls: [
            "A $\\Delta p_v$ veszteséget mindig a **kisebb energiájú (2-es) oldalhoz** kell hozzáadni (vagy az 1-esből kivonni).",
            "Nagy tartályfelszínen a sebesség elhanyagolható ($v_1 \\approx 0$), de a kilépő sugár sebessége ($v_2$) nem!"
          ],
          examLinks: [
            { title: "2026.01.15 Minta vizsgasor (3. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260115.pdf" },
            { title: "2026.06.18 Minta vizsgasor (3. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260618.pdf" },
            { title: "2023.01.26 Minta vizsgasor (3. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2023/vzh_BMEGEÁTARAM_20230126.pdf" },
            { title: "2022.01.20 Minta vizsgasor (3. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2022/vzh_BMEGEÁTARAM_20220120.pdf" }
          ],
          twists: [
            "<strong>Szivattyú jelleggörbe metszete:</strong> A csőhálózat ellenállás-görbéje ($\\Delta p_{\\text{rendszer}} = k \\cdot Q^2$) és a szivattyú jelleggörbéjének metszéspontjából kell meghatározni az üzemi pontot ($Q$ és $H$).",
            "<strong>Manométeres nyomásmérés:</strong> A csőben lévő nyomást higanyos vagy vízzel töltött U-csöves manométerrel adják meg, amit először át kell számítani Pascálra.",
            "<strong>Többágas / párhuzamos csőszakasz:</strong> A főág elágazik két párhuzamos csőre, ahol a nyomásesések egyenlők ($\\Delta p_{v1} = \\Delta p_{v2}$). "
          ],
          example: {
            prompt: "Egy tartályból $H = 10\\,\\text{m}$ szintkülönbséggel folyik ki víz egy $L = 20\\,\\text{m}$ hosszú, $d = 0{,}1\\,\\text{m}$ átmérőjű csövön ($\\lambda = 0{,}02$, $\\zeta_{\\text{össz}} = 2$). Mekkora a kilépő sebesség?",
            steps: [
              "Bernoulli (1: felszín, 2: kilépés): $\\rho g H = \\frac{\\rho}{2} v^2 \\left(1 + \\lambda \\frac{L}{d} + \\zeta_{\\text{össz}}\\right)$.",
              "Tényező: $1 + 0{,}02 \\cdot \\frac{20}{0{,}1} + 2 = 1 + 4 + 2 = 7$.",
              "Sebesség: $v = \\sqrt{\\frac{2 g H}{7}} = \\sqrt{\\frac{2 \\cdot 9{,}81 \\cdot 10}{7}} \\approx 5{,}29\\,\\text{m/s}$."
            ]
          },
          practice: {
            prompt: "Az előző példában legyen $H = 12\\,\\text{m}$, $L = 30\\,\\text{m}$, $d = 0{,}1\\,\\text{m}$, $\\lambda = 0{,}025$, $\\zeta_{\\text{össz}} = 1{,}5$. Számítsd ki a kilépő $v$ sebességet!",
            hint: "Számold ki először az $1 + \\lambda L/d + \\zeta_{\\text{össz}}$ zárójelet.",
            checkSolution: "Megoldás ellenőrzése: $1 + 0{,}025 \\cdot 300 + 1{,}5 = 10$, így $v = \\sqrt{2 \\cdot 9{,}81 \\cdot 12 / 10} \\approx 4{,}85\\,\\text{m/s}$."
          }
        }
      ],
      flashQuiz: [
        { q: "Melyik oldalra kerül a $\\Delta p_v$ a Bernoulli-egyenletben?", a: "Az áramlás irányába nézve a jobb (2-es) oldalra." },
        { q: "Mi a csősúrlódási nyomásveszteség képlete?", a: "$\\Delta p_s = \\lambda \\frac{L}{d} \\frac{\\rho}{2} v^2$." },
        { q: "Mikor vehető $v_1 \\approx 0$-nak a tartályfelszínen?", a: "Ha a tartály keresztmetszete sokkal nagyobb a csőénél ($A_1 \\gg A_2$)." }
      ]
    },
    {
      priority: 4,
      title: "Közepes, kevéspont",
      badge: "P4",
      tasks: [
        {
          id: "borda-carnot",
          title: "Borda-Carnot hirtelen keresztmetszet-növekedés",
          freq: "80.6% előfordulás (25/31 vizsgasor, 21/25 fakZH - kötelező levezetés!)",
          topicId: 11,
          formulasMemory: [
            "Veszteség: $\\Delta p_{\\text{BC}} = \\frac{\\rho}{2} (v_1 - v_2)^2 = \\left(1 - \\frac{A_1}{A_2}\\right)^2 \\frac{\\rho}{2} v_1^2$"
          ],
          formulasSheet: [
            "Veszteségtényező: $\\zeta_{\\text{BC}} = \\left(1 - \\frac{A_1}{A_2}\\right)^2$"
          ],
          recipe: [
            "Írd fel a kontinuitást: $v_2 = v_1 (A_1/A_2)$.",
            "Írd fel az impulzustételt és a Bernoulli-egyenletet a két keresztmetszet között.",
            "A kettőből fejezd ki $\\Delta p_{\\text{BC}}$-t."
          ],
          pitfalls: [
            "Mindig $(v_1 - v_2)^2$ a veszteség, NEM $v_1^2 - v_2^2$!"
          ],
          examLinks: [
            { title: "2026.01.22 Minta vizsgasor (4. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260122.pdf" },
            { title: "2025.12.18 Minta vizsgasor (4. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2025/vzh_BMEGEÁTARAM_20251218.pdf" },
            { title: "2022.06.02 Minta vizsgasor (4. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2022/vzh_BMEGEÁTARAM_20220602.pdf" }
          ],
          twists: [
            "<strong>Hirtelen keresztmetszet-csökkenés (Borda-Carnot helyett beszűkülés):</strong> Beszűkülésnél a keresztmetszet-csökkenést nem Borda-Carnot-val, hanem befűződéssel (vena contracta) és helyi veszteségtényezővel ($\\zeta$) számolják.",
            "<strong>Diffúzor (fokozatos bővülés):</strong> Ha a bővülés nem hirtelen, hanem kúpos diffúzorban történik, a veszteség lényegesen kisebb, amit a diffúzor hatásfokával vagy csökkentett $\\zeta$-val vesznek figyelembe."
          ],
          example: {
            prompt: "Egy cső átmérője hirtelen $d_1$-ről $2d_1$-re nő. Mekkora a $\\zeta_{\\text{BC}}$ tényező a $v_1$-re vonatkoztatva?",
            steps: [
              "Területarány: $A_1 / A_2 = (d_1 / 2d_1)^2 = 0{,}25$.",
              "$\\zeta_{\\text{BC}} = (1 - 0{,}25)^2 = 0{,}75^2 = 0{,}5625$."
            ]
          },
          practice: {
            prompt: "Ha $A_2 = 2 A_1$, mekkora a $\\zeta_{\\text{BC}}$ a $v_1$ sebességre vonatkoztatva?",
            hint: "Használd: $\\zeta = (1 - A_1/A_2)^2$.",
            checkSolution: "Megoldás ellenőrzése: $\\zeta_{\\text{BC}} = (1 - 0{,}5)^2 = 0{,}25$."
          }
        }
      ],
      flashQuiz: [
        { q: "Mi a Borda-Carnot veszteség képlete sebességekkel?", a: "$\\Delta p_{\\text{BC}} = \\frac{\\rho}{2}(v_1 - v_2)^2$." }
      ]
    },
    {
      priority: 5,
      title: "Nehéz, sokpont",
      badge: "P5",
      tasks: [
        {
          id: "aerodynamics",
          title: "Aerodinamikai erők, erőtényezők, siklószám",
          freq: "100% előfordulás (31/31 vizsgasor, 23/25 fakZH)",
          topicId: 17,
          formulasMemory: [
            "Felhajtóerő: $F_y = c_y \\frac{\\rho}{2} v_\\infty^2 A$",
            "Ellenállás: $F_x = c_x \\frac{\\rho}{2} v_\\infty^2 A$",
            "Siklószám: $\\varepsilon = F_y / F_x = c_y / c_x$"
          ],
          formulasSheet: [
            "Indukált ellenállás: $c_{xi} = \\frac{c_y^2}{\\pi \\Lambda}$"
          ],
          recipe: [
            "Határozd meg a dinamikus nyomást: $q = \\frac{\\rho}{2} v_\\infty^2$.",
            "Számítsd ki $F_y$-t és $F_x$-et az adott $A$ felülettel.",
            "Számold ki az eredő erőt ($\\sqrt{F_x^2 + F_y^2}$) vagy a siklószámot ($c_y / c_x$)."
          ],
          pitfalls: [
            "Szárnynál $A$ a felülnézeti szárnyfelület, nem a homlokfelület."
          ],
          examLinks: [
            { title: "2026.01.29 Minta vizsgasor (5. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260129.pdf" },
            { title: "2026.06.11 Minta vizsgasor (5. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260611.pdf" },
            { title: "2022.12.15 Minta vizsgasor (5. feladat)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2022/vzh_BMEGEÁTARAM_20221215.pdf" }
          ],
          twists: [
            "<strong>Véges szárny indukált ellenállása:</strong> Az össz-ellenállás nemcsak az alaktényezőből áll, hanem hozzáadódik az indukált ellenállás is ($c_x = c_{x0} + c_y^2 / (\\pi \\Lambda)$).",
            "<strong>Áramlási szög / állásszög változás:</strong> A felhajtóerő-tényező ($c_y$) az állásszög lineáris függvényeként van megadva ($c_y = m \\cdot (\\alpha - \\alpha_0)$)."
          ],
          example: {
            prompt: "Ha $c_y = 0{,}8$, $c_x = 0{,}04$, mekkora a siklószám?",
            steps: [
              "$\\varepsilon = \\frac{c_y}{c_x} = \\frac{0{,}8}{0{,}04} = 20$."
            ]
          },
          practice: {
            prompt: "Egy $v = 50\\,\\text{m/s}$-mal repülő szárnynál ($\\rho = 1{,}2\\,\\text{kg/m}^3$, $A = 10\\,\\text{m}^2$, $c_y = 0{,}6$) mekkora a felhajtóerő?",
            hint: "Először: $q = \\frac{1}{2} \\rho v^2$.",
            checkSolution: "Megoldás ellenőrzése: $q = 1500\\,\\text{Pa}$, így $F_y = 0{,}6 \\cdot 1500 \\cdot 10 = 9000\\,\\text{N} = 9\\,\\text{kN}$."
          }
        }
      ],
      flashQuiz: [
        { q: "Mi a siklószám képlete?", a: "$\\varepsilon = c_y / c_x = F_y / F_x$." }
      ]
    },
    {
      priority: 6,
      title: "Nehéz, kevéspont (utoljára hagyni)",
      badge: "P6",
      tasks: [
        {
          id: "boundary-layer-note",
          title: "Határréteg, örvénytételek, hasonlóság",
          freq: "Alacsonyabb vizsgagyakoriság (~35%)",
          topicId: 14,
          formulasMemory: [
            "Reynolds-szám: $\\text{Re} = \\frac{v L}{\\nu}$"
          ],
          formulasSheet: [
            "Froude-, Euler-, Mach- és Strouhal-szám"
          ],
          recipe: [
            "A 17 tétel nézetben tanuld át a rövid elméleti összefoglalót.",
            "Csak akkor fordíts rá sok időt, ha a P1–P3 szintek már biztosan mennek."
          ],
          pitfalls: [
            "Ne kezdd ezzel a felkészülést, ha szorít az idő."
          ],
          examLinks: [
            { title: "2026.06.25 Minta vizsgasor (Elmélet / Határréteg)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20260625.pdf" },
            { title: "2026.12.17 Minta vizsgasor (Elmélet)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2026/vzh_BMEGEÁTARAM_20261217.pdf" },
            { title: "2020.01.09 Minta vizsgasor (Hasonlóság)", path: "tananyagok/05_Vizsga/Korabbi_minta_vizsgasorok/2020/vzh_BMEGEÁTARAM_20200109.pdf" }
          ],
          twists: [
            "<strong>Modell- és prototípus átszámítás (Hasonlóságelmélet):</strong> Geometriai, dinamikus és kinematikai hasonlóság feltételeivel ($\\text{Re}_{\\text{modell}} = \\text{Re}_{\\text{prototípus}}$) kell kihozni a modellsebességet vagy erőt."
          ],
          example: {
            prompt: "Ebben a szintben főként rövid elméleti / fogalmi kérdések szerepelnek.",
            steps: [
              "Nézd meg a 8., 12., 13. és 14. tételt a Tételek fülön."
            ]
          },
          practice: {
            prompt: "Ismételd át a határréteg-leválás fizikai okát (pozitív nyomásgradiens: $\\partial p / \\partial x > 0$).",
            hint: "Áramlással ellentétes irányú nyomásnövekedés.",
            checkSolution: "Ellenőrzés: A fal közelében lelassult folyadékréteg a növekvő nyomás ellenében megáll, majd visszafordul."
          }
        }
      ],
      flashQuiz: [
        { q: "Milyen nyomásgradiens okoz határréteg-leválást?", a: "Pozitív (áramlás irányában növekvő) nyomásgradiens." }
      ]
    }
  ]
};
