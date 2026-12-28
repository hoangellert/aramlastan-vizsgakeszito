# Áramlástan tételek kivonatoló csomag – 4. rész ([14, 15, 16, 17])

## 14. tétel: Határréteg-áramlás és határréteg leválás
- **Kötelező levezetés:** nem
- **Vizsgagyakoriság:** 9/31 vizsgasor, 15/25 fakZH
- **Hivatalos kérdés:** Határréteg-áramlás jellemzése (sebességprofil, fali csúsztatófeszültség meghatározása, határréteg-vastagság definíciója, lamináris/turbulens határréteg tulajdonságai, Reynolds-szám). Határréteg leválás kialakulásának feltételei, a határréteg leválás elkerülésének / megszüntetésének különböző módjai.

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E120) eloadas.md` – 5. oldal
Def.: határréteg (lamináris / turbulens)
5
9. HATÁRRÉTEGEK
Fali (bőr-)
súrlódási
tényező (cf’)
(wall (skin) friction coefficient)
Dr. Suda Jenő Miklós
síklap
belépőéle
Átmeneti
pont
lamináris
Rövid átmeneti
tartomány
turbulens
Viszkózus
alapréteg
buffer
tartomány
Határréteg
elméleti határa
Sebességprofil: ux=f(y)
sebességkomponens az y
faltávolság függvényében, a
belépőéltől mért x távolságban
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_005_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_005_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E120) eloadas.md` – 10. oldal
Módszerek a határréteg leválás megszüntetésére / elkerülésére :
10
9. HATÁRRÉTEGEK
− 0 ↓       : fali csúsztatófeszültség csökkentése (pl. fal mozgatása, érdesség csökkentése)
− gradp ↓: nyomásgradiens csökkentése (diffúzor kúpszög, állásszög csökkentésével)
− v0 ↑       : sebesség növelése a fal melletti határrétegben (befúvás/elszívás, gyorsítás)
− leválás késleltetése: „botlódrót” („trip wire”), mint turbulencia generátor alkalmazása
Dr. Suda Jenő Miklós
„botlódrót” (turb.gen.)
(leválás késleltetés)
v0↑ sebesség növelés
(határréteg elszívás)
gradp  ↓csökkentése
(kúpszög csökkentése)
=0
0
0 ↓ csökkentése
(fal mozgatásával)
0
N-részre osztott diffúzor

’=/N
nincs elszívás
egyoldali elszívás
kétoldali elszívás
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_010_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_010_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E140) eloadas.md` – 22. oldal
11. AERODINAMIKA
22
Áramlásba helyezett testek: síklap
A)
B)
LAMINÁRIS
TURBULENS
𝛿99 határréteg vastagság
𝛿99
𝑥= 5,0
𝑅𝑒𝑥
𝛿99
𝑥= 0,37
5
𝑅𝑒𝑥
𝑐𝑓′ fali (bőr) súrlódási tényező
𝑐𝑓′ = 0,664
𝑅𝑒𝑥
𝑐𝑓′ = 0,0576
5 𝑅𝑒𝑥
𝑐𝑒,𝑓′ viszkózus ellenállástényező
𝑐𝑒,𝑓′ = 1,328
𝑅𝑒𝐿
𝑐𝑒,𝑓′ = 0,074
5
𝑅𝑒𝑥
A jellemző Reynolds-szám:
𝑅𝑒𝑥= v0 ∙𝑥
𝜈
= v0 ∙𝑥∙ρ
𝜇
Ahol x[m] a belépőéltől mért áramlás irányú távolság.
A síkjával párhuzamosan megfújt síklap esetén lamináris,
és turbulens áramlásra Blasius által meghatározott
aerodinamikai paraméterek:
𝑐𝑒= 𝑐𝑒,p+ 𝑐𝑒,𝑓′
S
S
𝐹𝑒,𝑓′ = 𝜌
2 v𝑟𝑒𝑓
2
𝑐𝑒,𝑓′𝑆
Viszkózus ellenálláserő síklap egyik oldalán:
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E120) eloadas.md` – 1. oldal
9. Határrétegek
Az Áramlástan előadást kiegészítő prezentáció
Dr. Suda Jenő Miklós, adjunktus
BME Áramlástan Tanszék
Felhasznált források:
Dr. Lajos Tamás: Az áramlástan alapjai c. tankönyv
Dr. Balogh Miklós: Turbulencia modellezése előadások
Dr. Suda Jenő Miklós: Járműáramlástan előadások
1
9. HATÁRRÉTEGEK
Dr. Suda Jenő Miklós
: a határréteg
vastagsága
A tapadás
törvénye miatt
álló fal perem
Viszkózus
tartomány
Faltól távoli,
súrlódásmentesnek
tekinthető tartomány
Sebesség-
profil
viszkozitás ×
sebességgradiens =
fali csúsztatófeszültség
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E120_eloadas/page_001_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E000) eloadas.md` – 4. oldal
AZ ÁRAMLÁSTAN ALAPJAI
producida por
Dr. Suda Jenő Miklós
starring
NEWTON, Isaac
EULER, Leonhard
LAGRANGE, Joseph Loise
GAUSS, Carl Friedrich
STOKES, George Gabriel
PASCAL, Blaise
BERNOULLI, Daniel
CORIOLIS, Gaspard, Gustave de
PRANDTL, Ludwig
PITOT, Henri
VENTURI, Jean Baptiste
BORDA, Jean-Charles
CARNOT, Nicolas Léonard Sali
THOMSON, William,
HELMHOLTZ, Hermann
PELTON, Lester A.
COANDA, Henri Marie
BLASIUS, Paul Richard Henrich
NAVIER, Claude Lois Marie H.
NIKURADZE, Johann
MOODY, Lewis Ferry
REYNOLDS, Osborne
FROUDE, William
STROUHAL, Cenek
WEBER, Moritz
y
MACH, Ernst
ÁT GPK BME
producida por
Dr. Suda Jenő Miklós
starring
NEWTON, Isaac
EULER, Leonhard
LAGRANGE, Joseph Loise
GAUSS, Carl Friedrich
STOKES, George Gabriel
PASCAL, Blaise
BERNOULLI, Daniel
CORIOLIS, Gaspard, Gustave de
PRANDTL, Ludwig
PITOT, Henri
VENTURI, Jean Baptiste
BORDA, Jean-Charles
CARNOT, Nicolas Léonard Sali
THOMSON, William,
HELMHOLTZ, Hermann
PELTON, Lester A.
COANDA, Henri Marie
BLASIUS, Paul Richard Henrich
NAVIER, Claude Lois Marie H.
NIKURADZE, Johann
MOODY, Lewis Ferry
REYNOLDS, Osborne
FROUDE, William
STROUHAL, Cenek
WEBER, Moritz
y
MACH, Ernst
ÁT GPK BME
un film de Dr. Suda Jenő Miklós
un film de Dr. Suda Jenő Miklós
nemzetközi
kooprodukció!
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_03.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 8. oldal
9

9. Fejezet
Határrétegek
395

9.1. lecke
Határrétegek, keveredési úthossz, univerzális faltörvény   M: 3V
9.1.1.pont
A határrétegek jellemzői
420

B5, B3, F, É, J
9.1.2. pont
A határréteg-egyenlet
422
K.9.1.1., KZ.9.2., TZ.9.1.
B5, B3* F
9.1.3. pont
A keveredési úthossz modell
425
K.9.1.2., T.9.1.1., KZ.9.3., TZ.9.2.
B5, B3* F,
9.1.4.pont
Sebességmegoszlás a turbulens határrétegben
427
K.9.1.3., T.9.1.2.
B5, F,

Feladatok
431
*csak az alapgondolat
9.2. lecke
A határréteg jellemzői, kiszorítás, hő, anyag és impulzusátadás   M: 2V
9.2.1.pont
A csőben kialakuló turbulens határréteg néhány jellemzője
433
K.9.2.1., K.9.2.2., T.9.2.1.
B5, F,
9.2.2.pont
A határréteg áramlás irányú fejlődése
436
KZ.9.1., KZ.9.4.
B5, B3, F, M, É, J
9.2.3.pont
A határréteg kiszorítási vastagsága
437
T.9.2.2.
B5, F,
9.2.4.pont
Hő- és anyagátadás a határrétegben
438
TZ.9.3.
B5, B3, F,

Feladatok
439

9.3. lecke
A határréteg leválás és a szekunder áramlások keletkezése   M: 1F + 19V
9.3.1.pont
A határrétegben csúsztatófeszültségek keletkeznek
441

B5, B3, F, É, J,
9.3.2. pont
A határréteg leválása
443
T.9.3.1., T.9.3.2., P.9.3.1.
B5, B3, F, É, J,
9.3.3.pont
Áramlás henger körül
447

B5, B3 F, É, J,
9.3.4.pont
Áramlás diffúzorban és a patkóörvény
449
T.9.3.1.
B5, B3, F,
9.3.5.pont
A leválás megszüntetése, befolyásolása
452
T.9.3.3.
B5, B3, F, É, J,
9.3.6.pont
A határréteg szekunder áramlást okoz
454
T.9.3.2.
B5, B3, F, É, J,

Feladatok
456

Fejezet záró feladatok
457

Megoldások
459

10. Fejezet
Hidraulika
461

10.1. lecke
Súrlódási veszteség, dimenzióanalízis   M: -
10.1.1.pont
A súrlódási veszteség
464
K.10.1.1., T.10.1.1.
B5, B3, F,
10.1.2. pont
A dimenzióanalízis
465
K.10.1.3., T.10.1.2.
B5, F,
10.1.3. pont
A dimenzióanalízis alkalmazása
467
K.10.1.2.
B5, B3* F, É, J,

Feladatok
468
* aza alapg

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 7. oldal
8
7.7.2. pont
A nyomáshullám amplitúdója és terjedési sebessége
333
K.7.7.1.,T.7.7.2., KZ.7.6.
B5, M
7.7.3.pont
A nyomáshullámok terjedése csőben
335

B5, M
7.7.4.pont
A sekélyvízi hullám terjedési sebessége
337
K.7.7.2., T.7.7.3.
M

Feladatok
339

Fejezet záró feladatok
341

Megoldások
344

8. Fejezet
A súrlódásos közegek áramlása
349

8.1. lecke
A nemnewtoni közegek és a mozgásegyenlet   M: -
8.1.1.pont
A nemnewtoni közegek
352
K.8.1.2., T.8.1.1., T.8.1.2.
B5, B3, F,
8.1.2. pont
A mozgásegyenlet
354

B5, B3*, F,
8.1.3. pont
A feszültségállapot és a sebességtér jellemzői közötti kapcsolat
356
K.8.1.1., TZ.8.10.
B5, B3*, F,
8.1.4.pont
A mozgásegyenlet legáltalánosabb alakja
360

B5, F,

Feladatok
361
* csak a fogalom, ill. megközelítés alapgondolata
8.2. lecke
A Navier-Stokes-egyenlet és néhány alkalmazása   M: 2V
8.2.1.pont
A Navier-Stokes-egyenlet
362
T.8.2.1., T.8.2.3.
B5, B3*, F, J*, É*,
8.2.2. pont
A Couette-áramlás
364
K.8.2.1., KZ.8.2., TZ.8.2., TZ.8.9.
F, M
8.2.3. pont
Lamináris (réteges) áramlás csőben
366
K.8.2.2., T.8.2.2., KZ.8.1., TZ.8.1., TZ.8.7.,
TZ.8.8.
B5, B3, F,
8.2.4. pont
Az örvénytranszport egyenlet
368

Feladatok
370
* csak a feltételek,(8.19) és (8.20) összefüggések
8.3. lecke
Lamináris és turbulens áramlások   M: 5V
8.3.1.pont
A Reynolds-féle kísérlet, lamináris és turbulens áramlások
371
K.8.3.2., T.8.3.1.
B5, B3, F, J**, É**,
8.3.2. pont
A turbulens áramlások jellemzése
373

B5, B3, F, J**, É**,
8.3.3.pont
Az időbeli átlagokra vonatkozó mozgásegyenlet
374

B5, B3*, F, J**, É**
8.3.4.pont
A látszólagos feszültségek
376
K.8.3.1., T.8.3.2.
B5, B3**, F,

Feladatok
380
* csak az alapgondolat és (8.38), (8.39), (8.40) ** csak alapgondolat
8.4. lecke
A turbulens áramlások numerikus szimulációja   M: 3V
8.4.1.pont
A turbulens áramlások jellemzői
381
K.

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_14gyak_2026o_peldak.md` – 7. oldal
7.PÉLDA (AERODINAMIKA - SÍKLAP)
Egy 2m×4m téglalap alakú, 3mm vékony acéllemezt kell
vontatnunk állandó 2m/s sebességgel nyugalomban lévő
1040kg/m3
sűrűségű
és
0,0012
kg/(m∙s)
viszkozitású
tengervízben. Melyik elrendezés a kedvezőbb? Az A) vagy a B)?
FELTÉTELEK: A lemez teljes mértékben a vízfelszín alatt van. A
lemez síkja párhuzamos a vontatási iránnyal és mindkét oldalán
lamináris határréteget tétezzen fel és az acéllemezt tekintse
merev vékony síklapnak, mely alakellenállása elhanyagolható,
csak viszkózus ellenállást vegyen figyelembe.
Ismertek az alábbiak: A síkjával párhuzamosan megfújt síklap
esetén a belépőéltől mért áramlás irányú x távolsággal definiáljuk
a határréteg-áramlásra jellemző Reynolds-számot:
𝑅𝑒𝑥= v0 ∙𝑥
𝜈
= v0 ∙𝑥∙ρ
𝜇

A síkjával párhuzamosan megfújt síklapra Blasius megoldását (lásd alábbi táblázat) használhatjuk a
súrlódásból származó fali (bőr) úrlódási tényezőt (𝑐𝑓′) és a viszkózus ellenállástényezőt (𝑐𝑒,𝑓′),
melyek a Reynolds-szám függvényeiként külön kifejezéssel adottak lamináris és turbulens
áramlásra.

LAMINÁRIS
TURBULENS
𝛿99 határréteg vastagság
𝛿99
𝑥= 5,0
√𝑅𝑒𝑥

𝛿99
𝑥= 0,37
√𝑅𝑒𝑥
5

𝑐𝑓′ fali (bőr) súrlódási tényező
𝑐𝑓′ = 0,664
√𝑅𝑒𝑥

𝑐𝑓′ = 0,0576
√𝑅𝑒𝑥
5

𝑐𝑒,𝑓′ viszkózus ellenállástényező
𝑐𝑒,𝑓′ = 1,328
√𝑅𝑒𝑥

𝑐𝑒,𝑓′ = 0,074
√𝑅𝑒𝑥
5

KÉRDÉS: A mellékelt ábrán látható A) vagy a B) elrendezés közül melyik esetén könnyebb a lemez
vontatása? Számolja ki mindkét esetre a lemezre ható ellenálláserőt és a legyőzendő aerodinamikai
veszteségteljesítményt! Mekkora mindkét esetben az acéllap kilépő élénél a határréteg vastagsága?
MEGOLDÁS
A síklap A) elrendezése esetén:
Reynolds-szám (x=4m):
𝑅𝑒𝑥= v0 ∙𝑥∙ρ
𝜇
= 2 ∙4 ∙1040
0,0012
= 6 933 333
A viszkózus ellenállástényező (x=L=4m):
𝑐𝑒,𝑓′ = 1,328
√𝑅𝑒𝐿
= 0,000504344
A viszkózus ellenálláserő a lemez mindkét
oldalán
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_007_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_007_img_02.png`

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_12-13gyak_2026o_peldak.md` – 1. oldal
1
12.+13. GYAKORLAT (12.+13. oktatási hetek)
Téma: hidraulika, nyomásveszteség taggal kibővített Bernoulli-egyenlet alkalmazása

HIDRAULIKA / SÚRLÓDÁSOS KÖZEG ÁRAMLÁSA / ELMÉLETI ÖSSZEFOGLALÓ

Egy áramvonal „1” és „2” pontja közötti összes hidraulikai elem ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
[Pa] nyomásveszteségeit
összegző taggal kibővített Bernoulli-egyenlet (𝜇≠0; 𝜇=áll.; 𝜌=áll.; stacioner állapot, potenciálos
erőtér, áramvonal kezdeti „1” és végső „2” pontjai között):
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝𝑣𝑒𝑠𝑧𝑡
′

A dimenziótlan [-] veszteségtényező a hidraulikai elemre jellemző dinamikus nyomásra
vonatkoztatott nyomásveszteség:
𝜁= ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
𝜌
2v2

Az áramlásra jellemző Reynolds-szám a tehetetlenségi és viszkózus erők hányadosával arányos:
𝑅𝑒= v0 ∙𝑙0
𝜈
= v0 ∙𝑙0 ∙𝜌
𝜇

ahol  v0 [m/s]
jellemző sebesség;
𝑙0 [m]
áramlásra jellemző hosszlépték (pl. cső esetén a belső átmérő 𝑙0 = Ø𝑑𝑐𝑠ő)
𝜈 [m2/s]
áramló folyadék kinematikai viszkozitása
𝜇 [kg/(m∙s)
áramló folyadék dinamikai viszkozitása (𝜇= 𝜈∙𝜌)
𝜌 [kg/m3]
áramló közeg sűrűsége
Csőáramlásban a lamináris/turbulens határ Reynolds-szám értéke 𝑅𝑒ℎ≅2300. Az áramlás
lamináris, ha 𝑅𝑒< 𝑅𝑒ℎ, illetve turbulens, ha 𝑅𝑒> 𝑅𝑒ℎ.
A Ø𝑑𝑐𝑠ő átmérőjű kör keresztmetszetű egyenes csőszakasz nyomásvesztesége:
∆𝑝𝑐𝑠ő
′
=
𝜌
2 v𝑐𝑠ő
2
𝐿𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő,     amelyre a veszteségtényező definíciószerűen 𝜁𝑐𝑠ő =
∆𝑝𝑐𝑠ő
′
𝜌
2v𝑐𝑠ő
2
= 𝐿𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő

Lamináris áramlás (𝑅𝑒< 2300) esetén a csősúrlódási tényező: 𝜆𝑐𝑠ő,𝑙𝑎𝑚=
64
𝑅𝑒. Turbulens áramlás és
hidraulikailag sima cső esetén a csősúrlódási tényező: 𝜆𝑡𝑢𝑟𝑏,𝑠𝑖𝑚𝑎=
0,316
√𝑅𝑒
4
 . Ez az ún. Blasius-formula,
amely 2300 < 𝑅𝑒< 2 ∙105 értéktartományban használható. Ennél nagyobb 𝑅𝑒-szám esetén,
illetve k [m] átlagos érdességmagasságú belső falú érdes cső esetén a Moody-diagram használandó:
turbulens áramlásra a 𝑅𝑒-szám és a d/k rela

---

## 15. tétel: Veszteséges (kibővített) Bernoulli-egyenlet és veszteségtényező
- **Kötelező levezetés:** nem
- **Vizsgagyakoriság:** 29/31 vizsgasor, 15/25 fakZH
- **Hivatalos kérdés:** Írja fel és értelmezze a súrlódási veszteségeket figyelembe vevő taggal kibővített Bernoulli-egyenletet! Fizikai alapelv, érvényességi feltételek. Magyarázza az egyenlet tagjainak jelentését. A veszteségtényező definíciója. Különböző hidraulikai elemekre a nyomásveszteség és a veszteségtényező értelmezése.

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E130) eloadas.md` – 12. oldal
12
10. HIDRAULIKA
Csőidomok, hidraulikai elemek áramlási vesztesége
(p’[Pa] nyomásveszteség és [-] veszteségtényező)
Nyomásveszteség:
Veszteségtényező:
∆𝒑′= 𝝆
𝟐v𝟐∙𝜻𝑩𝑬
𝜁=? [−]
∆𝒑′=? [𝑷𝒂]
𝜻= ∆𝒑′
𝒑𝒅𝒊𝒏
Dr. Suda Jenő Miklós
BEÖMLÉSI VESZTESÉG
lekerekített
belépés
H
g

p0
be

be
BEÖMLÉSI VESZTESÉG
Nem veszteségmentes
belépés
𝜁𝐵𝐸,𝑡𝑢𝑟𝑏≅0,07 (≅0)
𝜁𝐵𝐸,𝑙𝑎𝑚≅1,07
∆𝒑′= 𝝆
𝟐v𝟐∙𝜻𝑩𝑬
𝜁𝐵𝐸> 0
v
v
𝜁=? [−]
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E130) eloadas.md` – 17. oldal
17
10. HIDRAULIKA
Csőidomok, hidraulikai elemek áramlási vesztesége
(p’[Pa] nyomásveszteség és [-] veszteségtényező)
Dr. Suda Jenő Miklós
KILÉPÉSI
VESZTESÉG
CSŐBŐL KILÉPÉS NAGY
KERESZTMETSZETŰ
TARTÁLYBA VAGY
CSŐBŐL SZABADBA
∆𝑝′
𝐾𝐼= 𝜌
2 v12 ∙𝜁𝐾𝐼
𝜁𝐾𝐼=?
∆𝑝′
𝐾𝐼= ∆𝑝′
𝐵𝐶=
𝜌
2 (v1−v2)2
∆𝑝′
𝐾𝐼= 𝜌
2 (v1−0)2= 𝜌
2 v12 ∙𝜁𝐾𝐼
𝜁𝑘𝑖= 1 −2𝛼+ 𝛼2 = 1
𝛼= 𝐴1
𝐴2
≅0
v1 = v𝑐𝑠ő
v2 ≅0
𝐴1 ≪𝐴2
𝜁𝐾𝐼= 1
Vagy az  keresztmetszetviszonnyal
kifejezve a veszteségtényezőt:
A kilépési veszteség itt egy olyan
BC-idom típusú veszteségként
fogható fel, ahol a „2” pontbeli
tartály-keresztmetszet
sokkal-sokkal nagyobb, mint
a csőkeresztmetszet (A1<<A2),
ezért a folytonosság értelmében
miatt v1>>v2 , illetve v2≅0.
Csővégi kilépés szabadba
v1
v2 ≅0
Csőből kilépés tartályba
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_017_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_017_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E130) eloadas.md` – 18. oldal
18
10. HIDRAULIKA
Csőidomok, hidraulikai elemek áramlási vesztesége
(p’[Pa] nyomásveszteség és [-] veszteségtényező)
Dr. Suda Jenő Miklós
SZELEPEK,
TOLÓZÁRAK,
CSAPPANTYÚK
∆𝑝′
𝑠𝑧= 𝜌
2 v2 ∙𝜁𝑠𝑧
𝜁𝑠𝑧= 𝑓(𝑧á𝑟á𝑠 𝑚é𝑟𝑡é𝑘𝑒) −> 𝑡á𝑏𝑙á𝑧𝑎𝑡
∆𝑝′
𝑠𝑧= 𝜌
2 v22 v1
v2
−1
2
𝜁𝑠𝑧=
A2
A1
−1
2
𝜁𝑠𝑧,𝑚𝑖𝑛= 𝜁𝑠𝑧,𝑡𝑒𝑙𝑗.𝑛𝑦𝑖𝑡𝑜𝑡𝑡> 0
𝜁𝑠𝑧,𝑚𝑎𝑥= 𝜁𝑠𝑧,𝑡𝑒𝑙𝑗.𝑧á𝑟𝑡= ∞
𝜁𝑠𝑧
q𝑉
q𝑉,𝑚𝑎𝑥
0
zárt
1
nyitott
∞
𝜁𝑠𝑧,𝑚𝑖𝑛
𝜁𝑠𝑧,𝑚𝑎𝑥
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_018_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_018_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E130) eloadas.md` – 15. oldal
15
10. HIDRAULIKA
Csőidomok, hidraulikai elemek áramlási vesztesége
(p’[Pa] nyomásveszteség és [-] veszteségtényező)
Dr. Suda Jenő Miklós
HIRTELEN
KERESZTMETSZET-
CSÖKKENÉS
(kontrakció)
HIRTELEN
KERESZTMETSZET-
NÖVEKEDÉS
(BORDA-CARNOT IDOM)
hk
𝐴0
𝐴1
𝐴1′
𝛼= 𝐴1′
𝐴1
𝛼≅0,6 + 0,4 𝐴1
𝐴0
2
∆𝑝′
ℎ𝑘≅𝜌
2 (v1′−v1)2= 𝜌
2 v12
1
𝛼−1
2
∆𝑝′
ℎ𝑘≅𝜌
2 (v1′−v1)2= 𝜌
2 v12
1
𝛼−1
2
𝜁ℎ𝑘≅
1
𝛼−1
2
𝐴1
𝐴2
∆𝒑′
𝑩𝑪= 𝝆
𝟐(v𝟏−v𝟐)𝟐
∆𝑝′
𝐵𝐶= 𝜌
2 v12 1 −2 v2
v1
+ v2
v1
2
𝜁𝐵𝐶= 1 −2𝛼+ 𝛼2
𝛼= 𝐴1
𝐴2
v1
v2
v1
v1′
v0
𝜂𝑑𝑖𝑓𝑓,𝐵𝐶= 1 −𝐴2/𝐴1 −1
𝐴2/𝐴1+1
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E130) eloadas.md` – 13. oldal
13
10. HIDRAULIKA
Csőidomok, hidraulikai elemek áramlási vesztesége
(p’[Pa] nyomásveszteség és [-] veszteségtényező)
∆𝒑′
𝒌𝒐𝒏𝒇= 𝝆
𝟐v1
𝟐∙𝜻𝒌𝒐𝒏𝒇
Dr. Suda Jenő Miklós
𝜁𝑘𝑜𝑛𝑓= 0,01 ÷ 0,02 ≅0
KERESZTMETSZET-
CSÖKKENÉS
(konfúzor)
konf
𝐴1
𝐴2
v1
v2
∆𝒑′
𝒅𝒊𝒇𝒇= 𝝆
𝟐(v1
𝟐−v2
𝟐) ∙(𝟏−𝜼𝒅𝒊𝒇𝒇)
𝜁𝑑𝑖𝑓𝑓= (1 −𝛼2) ∙(1 −𝜂𝑑𝑖𝑓𝑓)
KERESZTMETSZET-
NÖVEKEDÉS
(diffúzor)
diff
𝐴1
𝐴2
v1
v2
𝜼𝒅𝒊𝒇𝒇= ∆𝒑𝒗𝒂𝒍ó𝒔
∆𝒑𝒊𝒅𝒆á𝒍𝒊𝒔
= ∆𝒑𝒊𝒅𝒆á𝒍𝒊𝒔−∆𝒑′
∆𝒑𝒊𝒅𝒆á𝒍𝒊𝒔
∆𝑝′
𝑑𝑖𝑓𝑓= 𝜌
2 v1
2
1 −𝐴1
𝐴2
2
∙(1 −𝜂𝑑𝑖𝑓𝑓)
𝛼= 𝐴1
𝐴2
𝑔𝑟𝑎𝑑𝑝
𝐿𝑑𝑖𝑓𝑓
𝜂𝑑𝑖𝑓𝑓,𝑜𝑝𝑡= 𝜂𝑑𝑖𝑓𝑓,𝑚𝑎𝑥= 85% ÷ 95 %
diff
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_02.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 8. oldal
9

9. Fejezet
Határrétegek
395

9.1. lecke
Határrétegek, keveredési úthossz, univerzális faltörvény   M: 3V
9.1.1.pont
A határrétegek jellemzői
420

B5, B3, F, É, J
9.1.2. pont
A határréteg-egyenlet
422
K.9.1.1., KZ.9.2., TZ.9.1.
B5, B3* F
9.1.3. pont
A keveredési úthossz modell
425
K.9.1.2., T.9.1.1., KZ.9.3., TZ.9.2.
B5, B3* F,
9.1.4.pont
Sebességmegoszlás a turbulens határrétegben
427
K.9.1.3., T.9.1.2.
B5, F,

Feladatok
431
*csak az alapgondolat
9.2. lecke
A határréteg jellemzői, kiszorítás, hő, anyag és impulzusátadás   M: 2V
9.2.1.pont
A csőben kialakuló turbulens határréteg néhány jellemzője
433
K.9.2.1., K.9.2.2., T.9.2.1.
B5, F,
9.2.2.pont
A határréteg áramlás irányú fejlődése
436
KZ.9.1., KZ.9.4.
B5, B3, F, M, É, J
9.2.3.pont
A határréteg kiszorítási vastagsága
437
T.9.2.2.
B5, F,
9.2.4.pont
Hő- és anyagátadás a határrétegben
438
TZ.9.3.
B5, B3, F,

Feladatok
439

9.3. lecke
A határréteg leválás és a szekunder áramlások keletkezése   M: 1F + 19V
9.3.1.pont
A határrétegben csúsztatófeszültségek keletkeznek
441

B5, B3, F, É, J,
9.3.2. pont
A határréteg leválása
443
T.9.3.1., T.9.3.2., P.9.3.1.
B5, B3, F, É, J,
9.3.3.pont
Áramlás henger körül
447

B5, B3 F, É, J,
9.3.4.pont
Áramlás diffúzorban és a patkóörvény
449
T.9.3.1.
B5, B3, F,
9.3.5.pont
A leválás megszüntetése, befolyásolása
452
T.9.3.3.
B5, B3, F, É, J,
9.3.6.pont
A határréteg szekunder áramlást okoz
454
T.9.3.2.
B5, B3, F, É, J,

Feladatok
456

Fejezet záró feladatok
457

Megoldások
459

10. Fejezet
Hidraulika
461

10.1. lecke
Súrlódási veszteség, dimenzióanalízis   M: -
10.1.1.pont
A súrlódási veszteség
464
K.10.1.1., T.10.1.1.
B5, B3, F,
10.1.2. pont
A dimenzióanalízis
465
K.10.1.3., T.10.1.2.
B5, F,
10.1.3. pont
A dimenzióanalízis alkalmazása
467
K.10.1.2.
B5, B3* F, É, J,

Feladatok
468
* aza alapg

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 9. oldal
10
10.3.3.pont
Szelepek, tolózárak, csappantyúk
484
K.10.3.2.
B5, B3, F,
10.3.4.pont
Hirtelen keresztmetszet-csökkenés
485

B5, F,
10.3.5.pont
Diffúzor
488
T.10.3.1., T.10.3.2., TZ.10.4.
B5, B3, F,
10.3.6.pont
Csőívek, könyökök
489

B5, B3, F,

Feladatok
492

10.4. lecke
Alkalmazási példák   M: 22F
10.4.1.pont
Házi vízellátó rendszer szivattyújának kiválasztása
493
T.10.4.1., T.10.4.2., KZ.10.1., KZ.10.2.;
P.10.4.1., 3., 5., 7., 8., 10. – 14., 18. – 22.
B5, B3, F,
10.4.2. pont
Áramlás tartályokat összekötő csőben
496
K.10.4.1.; P.10.4.2., 4., 6., 9., 15. – 17.
B5, B3, F,

Feladatok
497

Fejezet záró feladatok
499

Megoldások
502

11. Fejezet
Az áramlásba helyezett testekre ható erő
505

11.1. lecke
Az áramlási eredetű erő keletkezése, a körhengere ható erő  M: 1F + 14V
11.1.1.pont
Az áramlási eredetű erők keletkezése
507
K.11.1.1., TZ.11.1.
B5, B3, F, J, É,
11.1.2. pont
A körhengerre ható áramlási erő
511
K.11.2., K.11.1.3., K.11.1.4., T.11.1.1.,
T.11.1.2., TZ.11.2., P.11.1.1.
B5, B3*, F, M, É, J,
11.2.3.pont
Nem kör keresztmetszetű hengerek-re, lemezcsíkra, gömbre ható áramlási eredetű erő
518

M, É, J,

Feladatok
523
* csak a gondolatmenet legfontosabb elemei
11.2. lecke
Szárnyakra és hasábra ható áramlási eredetű erők, a szemcsedinamika alapjai  M: 3F + 5V:
11.2.1.pont
Áramlásba helyezett szárny
526
K.11.2.1., T.11.2.2., KZ.11.2., TZ.11.3.,
P.11.2.1., P.11.2.3.
B5, B3*, F,
11.2.2. pont
Hasábra ható áramlási erő
531
K.11.2.2.,  P.11.2.2.
G, E, F, M, É, J,
11.2.3. pont
Porszemcsék süllyedési sebessége és mozgásuk áramló gázban
535
K.11.2.3., T.11.2.1, KZ.11.3.
B5, B3**, F, M,

Feladatok
539
* (11.5)-(11.7) és a 11.6. ábra, **a gondolatmenet és eredménye
11.3. lecke
Közúti járművek áramlástanának alapjai   M: 3V
11.3.1. pont
A járműáramlástan feladatai és megközelítései

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_12-13gyak_2026o_peldak.md` – 1. oldal
1
12.+13. GYAKORLAT (12.+13. oktatási hetek)
Téma: hidraulika, nyomásveszteség taggal kibővített Bernoulli-egyenlet alkalmazása

HIDRAULIKA / SÚRLÓDÁSOS KÖZEG ÁRAMLÁSA / ELMÉLETI ÖSSZEFOGLALÓ

Egy áramvonal „1” és „2” pontja közötti összes hidraulikai elem ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
[Pa] nyomásveszteségeit
összegző taggal kibővített Bernoulli-egyenlet (𝜇≠0; 𝜇=áll.; 𝜌=áll.; stacioner állapot, potenciálos
erőtér, áramvonal kezdeti „1” és végső „2” pontjai között):
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝𝑣𝑒𝑠𝑧𝑡
′

A dimenziótlan [-] veszteségtényező a hidraulikai elemre jellemző dinamikus nyomásra
vonatkoztatott nyomásveszteség:
𝜁= ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
𝜌
2v2

Az áramlásra jellemző Reynolds-szám a tehetetlenségi és viszkózus erők hányadosával arányos:
𝑅𝑒= v0 ∙𝑙0
𝜈
= v0 ∙𝑙0 ∙𝜌
𝜇

ahol  v0 [m/s]
jellemző sebesség;
𝑙0 [m]
áramlásra jellemző hosszlépték (pl. cső esetén a belső átmérő 𝑙0 = Ø𝑑𝑐𝑠ő)
𝜈 [m2/s]
áramló folyadék kinematikai viszkozitása
𝜇 [kg/(m∙s)
áramló folyadék dinamikai viszkozitása (𝜇= 𝜈∙𝜌)
𝜌 [kg/m3]
áramló közeg sűrűsége
Csőáramlásban a lamináris/turbulens határ Reynolds-szám értéke 𝑅𝑒ℎ≅2300. Az áramlás
lamináris, ha 𝑅𝑒< 𝑅𝑒ℎ, illetve turbulens, ha 𝑅𝑒> 𝑅𝑒ℎ.
A Ø𝑑𝑐𝑠ő átmérőjű kör keresztmetszetű egyenes csőszakasz nyomásvesztesége:
∆𝑝𝑐𝑠ő
′
=
𝜌
2 v𝑐𝑠ő
2
𝐿𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő,     amelyre a veszteségtényező definíciószerűen 𝜁𝑐𝑠ő =
∆𝑝𝑐𝑠ő
′
𝜌
2v𝑐𝑠ő
2
= 𝐿𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő

Lamináris áramlás (𝑅𝑒< 2300) esetén a csősúrlódási tényező: 𝜆𝑐𝑠ő,𝑙𝑎𝑚=
64
𝑅𝑒. Turbulens áramlás és
hidraulikailag sima cső esetén a csősúrlódási tényező: 𝜆𝑡𝑢𝑟𝑏,𝑠𝑖𝑚𝑎=
0,316
√𝑅𝑒
4
 . Ez az ún. Blasius-formula,
amely 2300 < 𝑅𝑒< 2 ∙105 értéktartományban használható. Ennél nagyobb 𝑅𝑒-szám esetén,
illetve k [m] átlagos érdességmagasságú belső falú érdes cső esetén a Moody-diagram használandó:
turbulens áramlásra a 𝑅𝑒-szám és a d/k rela

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_12-13gyak_2026o_peldak.md` – 3. oldal
3
1.PÉLDA (HIDRAULIKA)
Egy vízszintes tengelyű csővezeték végére
szerelt, áramlás irányában hirtelen kiszélesedő
csőszakaszt, egy ún. Borda-Carnot (”BC”)
idomot mutat az ábra. A lev=1kg/m3 sűrűségű
meleg
levegő
„1”
keresztmetszetbeli
átlagsebessége v1=30m/s. A levegő a BC-
idomon keresztül áramolva – az A2 kilépő
keresztmetszetet már teljesen kitöltve – a p0
nyomású
szabadba
áramlik
ki
v2
átlagsebességgel.
Az
„1”
keresztmetszet
statikus nyomását egy vízzel töltött U-csöves
manométerrel mérjük, mely manométer másik
szára a p0 nyomásra nyitott. FELTÉTELEK:
Stacioner áramlás, összenyomhatatlan közeg.
Az A1 keresztmetszetű csőszakasz súrlódási
vesztesége elhanyagolható.
ADATOK:  lev=1kg/m3     víz=1000kg/m3    p0=105Pa       g=10 N/kg       A1=0,1m2       A2=0,15m2
KÉRDÉSEK:
A)Számítsa ki a BC idom nyomásveszteségét!

B)Határozza meg a manométer kitérését! h=?

C)A BC idom egy =180⁰ kúpszögű diffúzor. Számítsa ki a diffúzor hatásfokot! diff=?
MEGOLDÁS
A) A BC idom ∆𝑝𝐵𝐶
′
=
𝜌
2 (v1 −v2)2 nyomásveszteségét kifejező összefüggést ismerni kell, előadáson az
impulzustételes levezetése is szerepelt. A feltételink szerinti folytonosság tétel (v1A1=v2A2) alapján a
csőkeresztmetszetek és v1 ismeretében v2 kiáramlási sebesség ismert: v2=30
0,1
0,15 = 20m/s. Ezeket
behelyettesítve a BC idom nyomásvesztesége:
∆𝑝𝐵𝐶
′
= 𝜌
2 (v1 −v2)2 = 1
2 (30 −20)2 = 50𝑃𝑎
B) A manométer kitérésének kiszámításához szükségünk van p1 nyomásra. A veszteséges Bernoulli egyenlet
az „1” és „2” pontok közötti áramvonalon felírva:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∆𝑝𝐵𝐶
′
Ebből – rendezés után – kifejezhető a valós (𝑝2 −𝑝1) nyomáskülönbség (ismert, hogy z1=z2):
𝑝2 −𝑝1 = 𝜌
2 v1
2 −𝜌
2 v2
2 −∆𝑝𝐵𝐶
′
= 1
2 302 −1
2 202 −50 = 450 −200 −50 = 200𝑃𝑎
Ezt a valós (𝑝2 −𝑝1) nyomáskülönbséget az impulzust
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_04.png`

---

## 16. tétel: Csősúrlódási tényező, Moody-diagram, egyenértékű átmérő
- **Kötelező levezetés:** nem
- **Vizsgagyakoriság:** 31/31 vizsgasor, 25/25 fakZH
- **Hivatalos kérdés:** Ismertesse egyenes vezeték csősúrlódási tényezőjének és nyomásveszteségének meghatározását lamináris és turbulens áramlás esetén, kör és nem kör keresztmetszetű vezeték esetén, hidraulikailag sima és érdes belső falú vezeték esetén. Egyenértékű átmérő. Reynolds-szám. Moody-diagram használata.

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E130) eloadas.md` – 9. oldal
9
10. HIDRAULIKA
Egyenes csőszakaszra, ha adott v, L, d (vagy de), k, , ), akkor
a  csősúrlódási tényező meghatározása összefoglalva:
Dr. Suda Jenő Miklós
𝝀=?
LAMINÁRIS
Re < Rehatár2300
TURBULENS
Re > Rehatár2300
HIDRAULIKAILAG
SIMA CSŐ
𝜆𝑙𝑎𝑚= 64
𝑅𝑒
A Rehatár<Re<2∙105
tartományban az ún.
Blasius-képlettel:
𝜆𝑡𝑢𝑟𝑏= 0,316
4
𝑅𝑒
Ha Re>2∙105 , akkor
Moody-diagramból 𝜆
leolvasható.
ÉRDES CSŐ
A d/k relatív érdesség és
Re-szám alapján Moody-
diagramból 𝜆 leolvasható.
𝜆𝑡𝑢𝑟𝑏= 𝑓(𝑅𝑒; 𝑑
𝑘)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E130_eloadas/page_001_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E000) eloadas.md` – 4. oldal
AZ ÁRAMLÁSTAN ALAPJAI
producida por
Dr. Suda Jenő Miklós
starring
NEWTON, Isaac
EULER, Leonhard
LAGRANGE, Joseph Loise
GAUSS, Carl Friedrich
STOKES, George Gabriel
PASCAL, Blaise
BERNOULLI, Daniel
CORIOLIS, Gaspard, Gustave de
PRANDTL, Ludwig
PITOT, Henri
VENTURI, Jean Baptiste
BORDA, Jean-Charles
CARNOT, Nicolas Léonard Sali
THOMSON, William,
HELMHOLTZ, Hermann
PELTON, Lester A.
COANDA, Henri Marie
BLASIUS, Paul Richard Henrich
NAVIER, Claude Lois Marie H.
NIKURADZE, Johann
MOODY, Lewis Ferry
REYNOLDS, Osborne
FROUDE, William
STROUHAL, Cenek
WEBER, Moritz
y
MACH, Ernst
ÁT GPK BME
producida por
Dr. Suda Jenő Miklós
starring
NEWTON, Isaac
EULER, Leonhard
LAGRANGE, Joseph Loise
GAUSS, Carl Friedrich
STOKES, George Gabriel
PASCAL, Blaise
BERNOULLI, Daniel
CORIOLIS, Gaspard, Gustave de
PRANDTL, Ludwig
PITOT, Henri
VENTURI, Jean Baptiste
BORDA, Jean-Charles
CARNOT, Nicolas Léonard Sali
THOMSON, William,
HELMHOLTZ, Hermann
PELTON, Lester A.
COANDA, Henri Marie
BLASIUS, Paul Richard Henrich
NAVIER, Claude Lois Marie H.
NIKURADZE, Johann
MOODY, Lewis Ferry
REYNOLDS, Osborne
FROUDE, William
STROUHAL, Cenek
WEBER, Moritz
y
MACH, Ernst
ÁT GPK BME
un film de Dr. Suda Jenő Miklós
un film de Dr. Suda Jenő Miklós
nemzetközi
kooprodukció!
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E000) eloadas.md` – 5. oldal
AZ ÁRAMLÁSTAN ALAPJAI
rendezte
Dr. Suda Jenő Miklós
főszerepekben
NEWTON  Izsák
EULER  Lénárd
LAGRANGE  József Lajos
GAUSS  Károly Frigyes
STOKES  György Gábor
PASCAL  Balázs
BERNOULLI  Dániel
CORIOLIS  Gáspár Gusztáv
PRANDTL  Lajos
PITOT  Henrik
VENTURI  János
BORDA  János Károly
CARNOT  Miklós Lénárd Sanyi
THOMSON  Vilmos
HELMHOLTZ  Ervin
PELTON  Lázár A.
COANDA  Henrik Mária
BLASIUS  Pál Rihárd Henrik
NAVIER  Klaudiusz Lajos Mária
NIKURADZE  János
MOODY  Lajos Ferenc
REYNOLDS  Bernát
FROUDE  Vilmos
STROUHAL  Ignác
WEBER  Móric
és
MACH Ernő
ÁT GPK BME
rendezte
Dr. Suda Jenő Miklós
főszerepekben
NEWTON  Izsák
EULER  Lénárd
LAGRANGE  József Lajos
GAUSS  Károly Frigyes
STOKES  György Gábor
PASCAL  Balázs
BERNOULLI  Dániel
CORIOLIS  Gáspár Gusztáv
PRANDTL  Lajos
PITOT  Henrik
VENTURI  János
BORDA  János Károly
CARNOT  Miklós Lénárd Sanyi
THOMSON  Vilmos
HELMHOLTZ  Ervin
PELTON  Lázár A.
COANDA  Henrik Mária
BLASIUS  Pál Rihárd Henrik
NAVIER  Klaudiusz Lajos Mária
NIKURADZE  János
MOODY  Lajos Ferenc
REYNOLDS  Bernát
FROUDE  Vilmos
STROUHAL  Ignác
WEBER  Móric
és
MACH Ernő
ÁT GPK BME
un film de Dr. Suda Jenő Miklós
un film de Dr. Suda Jenő Miklós
brilliáns
szereposztás!
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_004_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_005_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E000_eloadas/page_005_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E020) eloadas.md` – 16. oldal
1.
Dr. Suda Jenő Miklós
16
CASTROL 5W-30
motorolaj dinamikai viszkozitása
-40°C és +150°C között:
Viszkozitás
(t=20˚C)
LEVEGŐ
VÍZ
OLAJ
GLICERIN
SZUROK
ÜVEG
„nü”:  [m2/s]
1 St = 0,0001 m2/s
„St”: stokes
15,5·10-6
1·10-6
1,4·10-4
1,19·10-3
2,09·105
3,85·1036
„mü” =· [kg/(m·s)]
[Pa· s] = [kg/(m·s)]
1 P= 0,1 Pa·s
„P”: poise
18·10-6
1·10-3
1,2·10-1
1,5·100
2,3·108
1·1040
Poiseuille, Jean-Louis-
Marie,  (szül. 1799. ápr. 22.
Párizs, Franciaország -
megh. 1869. dec. 26.
Párizs), francia orvos és
fiziológus; matematikai
formulát dolgozott ki a kör
keresztmetszetű csövekben
történő lamináris (nem
turbulens) áramlás
sebességének megadására.
Az összefüggés, amelyet
tőle függetlenül Gotthilf
Hagen német vízépítő
mérnök is felfedezett, ma
Hagen-Poiseuille-egyenlet
néven ismert.
 Poiseuille 1828-ban kapott
orvosi diplomát, Párizsban
kezdett praktizálni. A
vérkeringés iránti
érdeklődése vezette ahhoz
a kísérletsorozathoz,
amelyet vékony csövekben
áramló folyadékokkal
végzett, és amelynek
alapján levezette a nevét
viselő törvényt. Az egyenlet
kimondja, hogy az áramlás
sebességét a folyadék
súrlódása, a csőben fellépő
nyomáscsökkenés és a cső
átmérője szabja meg. Úgy
tartják, ő használt először
higanyos nyomásmérőt a
vérnyomás mérésére.
 = f(T)
 = f(T)
CASTROL 5W-30
motorolaj kinematikai viszkozitása
-40°C és +150°C között:
1.1.2. Newton viszkozitási törvénye
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_016_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_016_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_016_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E040) eloadas.md` – 29. oldal
SIMA / ÉRDES GÖMB (GOLFLABDA)
Dr. Suda Jenő Miklós
29
Re=1,5105 ;  Q=állandó szintfelületek; vz (a „z” irányú) sebességkomponens szerint színezve
3.
x
z
x
z
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E040_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E040_eloadas/page_029_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E040_eloadas/page_029_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E040_eloadas/page_029_img_03.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 8. oldal
9

9. Fejezet
Határrétegek
395

9.1. lecke
Határrétegek, keveredési úthossz, univerzális faltörvény   M: 3V
9.1.1.pont
A határrétegek jellemzői
420

B5, B3, F, É, J
9.1.2. pont
A határréteg-egyenlet
422
K.9.1.1., KZ.9.2., TZ.9.1.
B5, B3* F
9.1.3. pont
A keveredési úthossz modell
425
K.9.1.2., T.9.1.1., KZ.9.3., TZ.9.2.
B5, B3* F,
9.1.4.pont
Sebességmegoszlás a turbulens határrétegben
427
K.9.1.3., T.9.1.2.
B5, F,

Feladatok
431
*csak az alapgondolat
9.2. lecke
A határréteg jellemzői, kiszorítás, hő, anyag és impulzusátadás   M: 2V
9.2.1.pont
A csőben kialakuló turbulens határréteg néhány jellemzője
433
K.9.2.1., K.9.2.2., T.9.2.1.
B5, F,
9.2.2.pont
A határréteg áramlás irányú fejlődése
436
KZ.9.1., KZ.9.4.
B5, B3, F, M, É, J
9.2.3.pont
A határréteg kiszorítási vastagsága
437
T.9.2.2.
B5, F,
9.2.4.pont
Hő- és anyagátadás a határrétegben
438
TZ.9.3.
B5, B3, F,

Feladatok
439

9.3. lecke
A határréteg leválás és a szekunder áramlások keletkezése   M: 1F + 19V
9.3.1.pont
A határrétegben csúsztatófeszültségek keletkeznek
441

B5, B3, F, É, J,
9.3.2. pont
A határréteg leválása
443
T.9.3.1., T.9.3.2., P.9.3.1.
B5, B3, F, É, J,
9.3.3.pont
Áramlás henger körül
447

B5, B3 F, É, J,
9.3.4.pont
Áramlás diffúzorban és a patkóörvény
449
T.9.3.1.
B5, B3, F,
9.3.5.pont
A leválás megszüntetése, befolyásolása
452
T.9.3.3.
B5, B3, F, É, J,
9.3.6.pont
A határréteg szekunder áramlást okoz
454
T.9.3.2.
B5, B3, F, É, J,

Feladatok
456

Fejezet záró feladatok
457

Megoldások
459

10. Fejezet
Hidraulika
461

10.1. lecke
Súrlódási veszteség, dimenzióanalízis   M: -
10.1.1.pont
A súrlódási veszteség
464
K.10.1.1., T.10.1.1.
B5, B3, F,
10.1.2. pont
A dimenzióanalízis
465
K.10.1.3., T.10.1.2.
B5, F,
10.1.3. pont
A dimenzióanalízis alkalmazása
467
K.10.1.2.
B5, B3* F, É, J,

Feladatok
468
* aza alapg

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_12-13gyak_2026o_peldak.md` – 12. oldal
12

9.PÉLDA (HIDRAULIKA -nem kör keresztmetszetű vezeték)
„A” csoport                                                                      „B” csoport
Egy ab téglalap keresztmetszetű, hidraulikailag simának tekinthető, L=100m hosszú
légcsatornában meleg levegő (=1kg/m3, =2∙10-5m2/s) áramlik alábbi sebességgel:
„A” csoport:

„B” csoport:
v=10m/s

v=20m/s
FELTÉTELEK: stacioner áramlás, =áll., =áll.
ADATOK:
„A” csoport:

„B” csoport:
a=200mm;  b=400mm

a=400mm;  b=600mm
KÉRDÉS:
A)Határozza meg a csősúrlódási tényező értékét!
B)Számítsa ki a csősúrlódás nyomásveszteségének értékét! (p’cső)!

MEGOLDÁS
A)Határozza meg a csősúrlódási tényező értékét!
A de egyenértékű csőátmérő a 𝑑𝑒=
4∙𝐴∎
𝐾∎
 kifejezés alapján számítható, ahol 𝐴∎ a vezetékben áramló
folyadék áramlási keresztmetszetét, illetve 𝐾∎ a vezeték folyadék által nedvesített kerületét jelöli a
nem kör keresztmetszetű vezetékben. Így meghatározható a nyomásveszteség szempontjából
egyenértékű kör keresztmetszetű csővezeték egyenértékű átmérője.

„A” csoport:

„B” csoport:
𝑑𝑒=
4∙𝐴∎
𝐾∎
=
4∙(0,2∙0,4)
2∙(0,2+0,4)=0,267m

𝑑𝑒=
4∙𝐴∎
𝐾∎
=
4∙(0,4∙0,6)
2∙(0,4+0,6)=0,480m

A Reynolds-számot is az egyenértékű átmérővel, mint jellemző hosszléptékkel számoljuk:
𝑅𝑒= v0 ∙𝑙0 ∙𝜌
𝜇
= v𝑐𝑠ő ∙𝑑𝑒∙𝜌
𝜇
= v𝑐𝑠ő ∙𝑑𝑒
𝜈

„A” csoport:

„B” csoport:
Re=133500 (turbulens)

Re=480000 (turbulens)

Az A) esetben használhatjuk a Blasius-képletet, amely a lamináris/turbulens határ-Reynolds-szám
Rehatár=2300 és kb. 200000 értékű Reynolds-szám között érvényes.
„A” csoport:

„B” csoport:
𝝀𝒕𝒖𝒓𝒃=
𝟎,𝟑𝟏𝟔
√𝑹𝒆
𝟒
=0,016531671 (≈0,0165)

𝝀𝒕𝒖𝒓𝒃=
𝟎,𝟑𝟏𝟔
√𝑹𝒆
𝟒
=0,012005403 (≈0,012)

Látható, hogy B) csoport esetben Re>2·105, ezért a Blasius-képlet csak durva közelítő értéket ad.
Helyesen a Moody-diagramból kell leolvasni ilyen nagy Re-szám esetén a csősúrlódási tényező

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_12-13gyak_2026o_peldak.md` – 1. oldal
1
12.+13. GYAKORLAT (12.+13. oktatási hetek)
Téma: hidraulika, nyomásveszteség taggal kibővített Bernoulli-egyenlet alkalmazása

HIDRAULIKA / SÚRLÓDÁSOS KÖZEG ÁRAMLÁSA / ELMÉLETI ÖSSZEFOGLALÓ

Egy áramvonal „1” és „2” pontja közötti összes hidraulikai elem ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
[Pa] nyomásveszteségeit
összegző taggal kibővített Bernoulli-egyenlet (𝜇≠0; 𝜇=áll.; 𝜌=áll.; stacioner állapot, potenciálos
erőtér, áramvonal kezdeti „1” és végső „2” pontjai között):
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝𝑣𝑒𝑠𝑧𝑡
′

A dimenziótlan [-] veszteségtényező a hidraulikai elemre jellemző dinamikus nyomásra
vonatkoztatott nyomásveszteség:
𝜁= ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
𝜌
2v2

Az áramlásra jellemző Reynolds-szám a tehetetlenségi és viszkózus erők hányadosával arányos:
𝑅𝑒= v0 ∙𝑙0
𝜈
= v0 ∙𝑙0 ∙𝜌
𝜇

ahol  v0 [m/s]
jellemző sebesség;
𝑙0 [m]
áramlásra jellemző hosszlépték (pl. cső esetén a belső átmérő 𝑙0 = Ø𝑑𝑐𝑠ő)
𝜈 [m2/s]
áramló folyadék kinematikai viszkozitása
𝜇 [kg/(m∙s)
áramló folyadék dinamikai viszkozitása (𝜇= 𝜈∙𝜌)
𝜌 [kg/m3]
áramló közeg sűrűsége
Csőáramlásban a lamináris/turbulens határ Reynolds-szám értéke 𝑅𝑒ℎ≅2300. Az áramlás
lamináris, ha 𝑅𝑒< 𝑅𝑒ℎ, illetve turbulens, ha 𝑅𝑒> 𝑅𝑒ℎ.
A Ø𝑑𝑐𝑠ő átmérőjű kör keresztmetszetű egyenes csőszakasz nyomásvesztesége:
∆𝑝𝑐𝑠ő
′
=
𝜌
2 v𝑐𝑠ő
2
𝐿𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő,     amelyre a veszteségtényező definíciószerűen 𝜁𝑐𝑠ő =
∆𝑝𝑐𝑠ő
′
𝜌
2v𝑐𝑠ő
2
= 𝐿𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő

Lamináris áramlás (𝑅𝑒< 2300) esetén a csősúrlódási tényező: 𝜆𝑐𝑠ő,𝑙𝑎𝑚=
64
𝑅𝑒. Turbulens áramlás és
hidraulikailag sima cső esetén a csősúrlódási tényező: 𝜆𝑡𝑢𝑟𝑏,𝑠𝑖𝑚𝑎=
0,316
√𝑅𝑒
4
 . Ez az ún. Blasius-formula,
amely 2300 < 𝑅𝑒< 2 ∙105 értéktartományban használható. Ennél nagyobb 𝑅𝑒-szám esetén,
illetve k [m] átlagos érdességmagasságú belső falú érdes cső esetén a Moody-diagram használandó:
turbulens áramlásra a 𝑅𝑒-szám és a d/k rela

---

## 17. tétel: Aerodinamikai erők, erőtényezők, siklószám
- **Kötelező levezetés:** nem
- **Vizsgagyakoriság:** 31/31 vizsgasor, 23/25 fakZH
- **Hivatalos kérdés:** Áramlásba helyezett testre ható aerodinamikai erővektor iránykomponenseinek, illetve a nyomásból ill. súrlódásból származó összetevőinek ismertetése. Erőtényezők, nyomástényező, fali (bőr) súrlódási tényező, siklószám, ellenállásfelület, aerodinamikai veszteségteljesítmény. Magyarázza egy tetszőleges alakú áramlásba helyezett testre ható erő komponenseit a felületi nyomáseloszlás és az áramvonalak alapján!

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E140) eloadas.md` – 23. oldal
Dr. Suda Jenő Miklós
11. AERODINAMIKA
23
vref               :   megfúvási sebesség (m/s)

:   állásszög (°)
Aref=h∙l  :  jellemző ref. keresztmetszet (m2)
h             :  szárny húrhossz (m)
l              :  szárny hossz (m)
„Fe” ellenálláserő
„D” drag force
„W” Widerstandskraft
„Ff” felhajtóerő
„L” lift force
„A” Auftriebskraft
𝑐𝑒=
𝐹𝑒
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
𝑐𝑓=
𝐹𝑓
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
𝑆= 𝑐𝑓
𝑐𝑒
= 𝐹𝑓
𝐹𝑒
Ellenállástényező
Felhajtóerő-tényező
Áramlásba helyezett szárny:
Aerodinamikai erőtényezők:                   Siklószám:
𝑆(𝛼= 6°) =
𝑐𝑓
𝑐𝑒
=
1,04
0,015=69
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_023_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_023_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E140) eloadas.md` – 8. oldal
Dr. Suda Jenő Miklós
11. AERODINAMIKA
8
𝑐𝑒=
𝐹𝑒
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
= 𝐹𝑒,𝑝+ 𝐹𝑒,𝑓′
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
= 𝑐𝑒,𝑝+ 𝑐𝑒,𝑓′
𝑐𝑓=
𝐹𝑓
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
= 𝐹𝑓,𝑝+ 𝐹𝑓,𝑓′
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
= 𝑐𝑓,𝑝+ 𝑐𝑓,𝑓′
𝑐𝑜=
𝐹𝑜
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
= 𝐹𝑜,𝑝+ 𝐹𝑜,𝑓′
𝑝𝑑𝑖𝑛𝐴𝑟𝑒𝑓
= 𝑐𝑜,𝑝+ 𝑐𝑜,𝑓′
X irány: Ellenállástényező
Z irány: Felhajtóerő-tényező
Y irány: Oldalerő-tényező
Aerodinamikai erőtényezők alakfüggő és viszkózus tagra:
alak ellenállástényező + viszkózus ellenállástényező
alak ellenálláserő + viszkózus ellenálláserő
nyomáseloszlásból + viszkózus erőkből
nyomáseloszlásból + viszkózus erőkből
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E140) eloadas.md` – 4. oldal
Dr. Suda Jenő Miklós
Nyomástényező-eloszlás karosszérián (v.ö. görbült áramvonalak -> Euler-egyenlet)
4
11. AERODINAMIKA
Mercedes Benz A-class (W168)
Személyautó front felületi nyomástényező-eloszlás (cp) és áramvonalak
Személyautó felületi nyomástényező-eloszlás (cp)
Személyautó felületi nyomástényező-eloszlás (cp)
Szélcsatornában áramlás láthatóvá tétele áramvonalakkal
Aerodinamikai erő (nyomáseloszlásból és súrlódásból)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_004_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_05.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_004_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E140) eloadas.md` – 9. oldal
Dr. Suda Jenő Miklós
11. AERODINAMIKA
9
https://mechanixillustrated.technicacuriosa.com/2017/03/04/an-introduction-to-automobile-aerodynamics/
Felhajtóerő-tényező (cf) és ellenállástényező (ce) tipikus testek ill. járműalakok esetén.
Ellenállástényező (ce), felhajtóerő-tényező (cf) :
Tengelyszimmetrikus, kis
ellenállástényezőjű
áramvonalas test
(cseppforma)
Félcsepp alakú kis
ellenállástényezőjű
járműforma, kerekekkel
kiegészítve, talaj közelében
Generikus
személyautó
járműalak
Versenyautó
prototípus
cf
ce
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_009_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E140) eloadas.md` – 24. oldal
Dr. Suda Jenő Miklós
11. AERODINAMIKA
24
Járműáramlástan
Különböző homlokfal és
hátfal kialakítások hatása az
ellenállástényezőre.
cD,min
cD,max
cD
F-D                         F-C                      F-B                       F-A
Modification of the FRONT („F”) section
R-A
R-B
R-C
R-D
Modification of the REAR („R”) section
„BEST”
„WORST”
Karl Schlör áramvonalas autója
(„Schlörwagen” 1939)
Ellenállástényező ce=0,15 (vmax=84 mph)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_001_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_024_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_024_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E140_eloadas/page_024_img_03.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 9. oldal
10
10.3.3.pont
Szelepek, tolózárak, csappantyúk
484
K.10.3.2.
B5, B3, F,
10.3.4.pont
Hirtelen keresztmetszet-csökkenés
485

B5, F,
10.3.5.pont
Diffúzor
488
T.10.3.1., T.10.3.2., TZ.10.4.
B5, B3, F,
10.3.6.pont
Csőívek, könyökök
489

B5, B3, F,

Feladatok
492

10.4. lecke
Alkalmazási példák   M: 22F
10.4.1.pont
Házi vízellátó rendszer szivattyújának kiválasztása
493
T.10.4.1., T.10.4.2., KZ.10.1., KZ.10.2.;
P.10.4.1., 3., 5., 7., 8., 10. – 14., 18. – 22.
B5, B3, F,
10.4.2. pont
Áramlás tartályokat összekötő csőben
496
K.10.4.1.; P.10.4.2., 4., 6., 9., 15. – 17.
B5, B3, F,

Feladatok
497

Fejezet záró feladatok
499

Megoldások
502

11. Fejezet
Az áramlásba helyezett testekre ható erő
505

11.1. lecke
Az áramlási eredetű erő keletkezése, a körhengere ható erő  M: 1F + 14V
11.1.1.pont
Az áramlási eredetű erők keletkezése
507
K.11.1.1., TZ.11.1.
B5, B3, F, J, É,
11.1.2. pont
A körhengerre ható áramlási erő
511
K.11.2., K.11.1.3., K.11.1.4., T.11.1.1.,
T.11.1.2., TZ.11.2., P.11.1.1.
B5, B3*, F, M, É, J,
11.2.3.pont
Nem kör keresztmetszetű hengerek-re, lemezcsíkra, gömbre ható áramlási eredetű erő
518

M, É, J,

Feladatok
523
* csak a gondolatmenet legfontosabb elemei
11.2. lecke
Szárnyakra és hasábra ható áramlási eredetű erők, a szemcsedinamika alapjai  M: 3F + 5V:
11.2.1.pont
Áramlásba helyezett szárny
526
K.11.2.1., T.11.2.2., KZ.11.2., TZ.11.3.,
P.11.2.1., P.11.2.3.
B5, B3*, F,
11.2.2. pont
Hasábra ható áramlási erő
531
K.11.2.2.,  P.11.2.2.
G, E, F, M, É, J,
11.2.3. pont
Porszemcsék süllyedési sebessége és mozgásuk áramló gázban
535
K.11.2.3., T.11.2.1, KZ.11.3.
B5, B3**, F, M,

Feladatok
539
* (11.5)-(11.7) és a 11.6. ábra, **a gondolatmenet és eredménye
11.3. lecke
Közúti járművek áramlástanának alapjai   M: 3V
11.3.1. pont
A járműáramlástan feladatai és megközelítései

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_14gyak_2026o_peldak.md` – 9. oldal
+PÉLDA (AERODINAMIKA, otthoni gyakorláshoz)
Az ábra egy Mercedes-Benz E-Class Cabriolet autót mutat, mely nyitott és
zárt tetővel is használható. A zárójelben lévő értékek a nyitott tetőhöz
képesti változást jelzik. Az autó nyitott tetővel v=144km/h állandó
sebességgel egyenes, vízszintes úton szélcsendben halad.
TETŐ
NYITOTT
ZÁRT
ellenállástényező [-]
0,280
0,252   (-10%)
felhajtóerő-tényező [-]
0,300
0,330  (+10%)
ref. keresztmetszet [m2]
2,1100
2,2155  (+5%)
ADATOK: g=10N/kg; p0=105Pa; 𝑙0 = √𝐴𝑟𝑒𝑓; lev=1,2kg/m3;  lev=15∙10-6m2/s;
KÉRDÉSEK:
A)Jelöljön az ábrán „T” betűvel egy torlópontot és számítsa ki a torlóponti nyomást!
B)Számítsa ki az autóra ható aerodinamikai ellenálláserőt és felhajtóerőt!
C)Mekkorára változik az autó sebessége zárt tetővel, ha az autóra ható ellenálláserő +10%-kal nő a nyitott
tetős kivitelhez képest?
+PÉLDA (AERODINAMIKA, otthoni gyakorláshoz)
Szélcsendben, vízszintes, egyenes úton állandó v=50km/h sebességgel halad Mr.
Bean a képen látható módon: tetőre rögzített fotelben ülve vezet. A teljes
konfigurációra az ellenállástényező 0,72 értékű, felhajtóerő-tényezője pedig 0,4
értékű. ADATOK:
Aref =2,5m2; 𝑙0 = √𝐴𝑟𝑒𝑓;
lev=1,2kg/m3; lev=15∙10-6m2/s; p0=105Pa; g=10N/kg
KÉRDÉSEK:
A)Számítsa ki a torlóponti nyomás, az ellenálláserő, a felhajtóerő, az aerodinamikai
veszteségteljesítmény, és a Reynolds-szám értékét a fent megadott adatokra!
B)Mr. Bean igen merész, ki szeretné próbálni, hogy mekkora az autó végsebessége így, fotellal a tetőn. A
motorteljesítményt ismerve azt becsli, hogy legfeljebb 55kW áll rendelkezésére az aerodinamikai
veszteségteljesítmény legyőzésére. Feltételezi, hogy az ellenállástényezője nagyobb sebességen nem
változik: 0,72 értékű marad. Számítsa ki az autó végsebességét!
C)Mr. Bean rádöbben, hogy sajnos túl lassú ezzel a k
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_009_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_009_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_009_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_009_img_04.png`

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_14gyak_2026o_peldak.md` – 10. oldal
+PÉLDA (AERODINAMIKA, otthoni gyakorláshoz)
Egy autó karosszériáját 1,4 mm vastag rozsdamentes acéllemezek
borítják. Az európai gyalogosbiztonsági előírások legalább 3,2 mm
lekerekítési sugarat írnak elő a járműkarosszéria elemek éleire,
amelyet ezzel a lemezekkel nem tud a gyártó megvalósítani, így
autójával képtelen betörni az európai piacra addig, ameddig a
karosszéria jelenlegi éles élei lekerekítési sugarát meg nem tudja
növelni legalább az előírtra.

ADATOK:
g=10 N/kg
p0=105 Pa
lev=1,2 kg/m3

lev=18·10-6 kg/(m·s)

mautó=3,5t

Pmotor,max=621kW

ce=0,39
cf=0,25

Avet=3,3m2

KÉRDÉSEK:
A)Tekintsük azt az állapotot, amikor az autó akkora állandó v sebességgel halad, amikor az aktuális
motorteljesítmény a Pmotor,max maximális motorteljesítmény 25%-a. Ekkor az aktuális motorteljesítmény
72%-a fordítódik az aerodinamikai ellenállásra. Kérdés: Mekkora v sebességgel halad ekkor az autó,
mekkora az áramlásra jellemző Reynolds-szám, mekkora az autóra ható ellenálláserő és a felhajtóerő?
B)100% motorteljesítmény leadásakor (végsebességen) haladva, feltételezve, hogy a fenti 72% érték és
minden aerodinamikai erőtényező azonos, eléri-e az autó súlyának 10%-át az autóra ható felhajtóerő
értéke?
C)Jövőre a mérnököknek sikerül majd megoldaniuk az él-lekerekítés problémáját. Ezzel ráadásul az
ellenállástényező is javulni fog, így az él-lekerekített autó az A) pontbeli értéknél 10%-kal nagyobb
sebességgel képes haladni ugyanakkora aerodinamikai veszteségteljesítmény árán. Kérdés: Mekkora az él-
lekerekített autó ellenállástényezője? Hány %-kal javult az előzőhöz képest?
D) Sajnos nincs szélcsatornája az autógyártónak, csak vízcsatornája. Mekkora sebességű vízáramlásba kell
helyeznie az áttervezett autó M 1:5 méretarányban lekicsinyített autómodelljét a vízcsatornában (víz=10-6
m2/
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_010_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_14gyak_2026o_peldak/page_010_img_02.png`

---
