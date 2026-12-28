# ARAMLASTAN_12-13gyak_2026o_peldak

- **Forrás PDF:** `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_12-13gyak_2026o_peldak.pdf`
- **Kategória:** `03_Gyakorlat/Gyakorlati_peldak`
- **Oldalszám:** 14

---

## 1. oldal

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
turbulens áramlásra a 𝑅𝑒-szám és a d/k relatív átlagos érdességmagasság ismeretében a 𝜆𝑡𝑢𝑟𝑏,é𝑟𝑑𝑒𝑠
a csősúrlódási tényező a diagramból leolvasható.

Nem kör keresztmetszetű vezetékek esetén 𝑑𝑒=
4𝐴∎
𝐾∎
 egyenértékű átmérővel számított 𝑅𝑒-szám és
∆𝑝𝑐𝑠ő
′
 számítható, ahol 𝐴∎ [m2] a nem kör keresztmetszetű vezeték folyadék által kitöltött
keresztmetszete és 𝐾∎[m] a nem kör keresztmetszetű vezeték folyadék által nedvesített kerülete.

Főbb hidraulikai elemek:
- kör és nem kör keresztmetszetű egyenes csőszakaszok,
- keresztmetszet-változások: belépés és kilépés, Borda-Carnot-idom, kontrakció, konfúzor,
diffúzor,
- elzárószerkezetek: csap, szelep, tolózár, zsalu stb.,
- irányterelést megvalósító elemek: csőív, csőkönyök stb.,
- porózus elemek: rács, szűrő, szita, perforált lemez stb.

Típuspéldák: A) A v sebesség (vagy pl. qV térfogatáram) ismert és keressük a ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
vagy  értékét!
B) ∆𝑝𝑣𝑒𝑠𝑧𝑡
′
vagy  értéke ismert és keressük a v áramlási sebességet! (iteráció!)

---

## 2. oldal

2

A csősúrlódási tényező
meghatározása:
LAMINÁRIS ÁRAMLÁS
Re<2300
TURBULENS ÁRAMLÁS
2300<Re
SIMA
𝜆𝑙𝑎𝑚= 64
𝑅𝑒
Ha 2300 < Re < 2·105:
𝜆𝑡𝑢𝑟𝑏,𝑠𝑖𝑚𝑎= 0,316
√𝑅𝑒
4

(Blasius formula)
-------------------------------------
Ha 2·105 < Re, akkor 𝜆𝑡𝑢𝑟𝑏,𝑠𝑖𝑚𝑎 a
Moody-diagramból leolvasandó.
ÉRDES
𝜆𝑡𝑢𝑟𝑏,𝑠𝑖𝑚𝑎 értéke a Re-szám és
d/k relatív átlagos
érdességmagasság függvényében
a Moody-diagramból
leolvasandó.

### Ábrák / képek

![Ábra – 2. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_002_img_01.png)

---

## 3. oldal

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
Ezt a valós (𝑝2 −𝑝1) nyomáskülönbséget az impulzustétel segítségével is levezettük (lásd előadás),
𝑝2 −𝑝1 = 𝜌v2(v1 −v2) = 1 ∙20 ∙(30 −20) = 200𝑃𝑎
de a fenti 𝑝2 −𝑝1 = 𝜌v2(v1 −v2) alak megjegyzése felesleges, már azért is, mert a BC-idom
nyomásveszteségének ∆𝑝𝐵𝐶
′
=
𝜌
2 (v1 −v2)2 kifejezését kötelező tudni. A manométer mérőfolyadék
sűrűségét jelölje 𝜌𝑚𝑓, a közeg sűrűségét pedig 𝜌𝑘, így a ∆𝑝= (𝜌𝑚𝑓−𝜌𝑘) ∙𝑔∙∆ℎ manométer-egyenletet
𝜌𝑚𝑓>>𝜌𝑘 miatt a ∆𝑝≅𝜌𝑚𝑓∙𝑔∙∆ℎ alakra egyszerűsítve felírva kapjuk:
∆𝑝= 𝑝2 −𝑝1 ≅𝜌𝑣í𝑧∙𝑔∙∆ℎ
Ebből kifejezve a manométer kitérését:
∆ℎ≅𝑝2 −𝑝1
𝜌𝑣í𝑧∙𝑔=
200
1000 ∙10 = 0,02𝑚= 20𝑚𝑚
Amennyiben a mérőfolyadék  𝜌𝑚𝑓 és a közeg 𝜌𝑘 sűrűsége összemérhető (p. higany mérőfolyadék és víz közeg
esetén), akkor ∆𝑝= 𝑝2 −𝑝1 = (𝜌𝑚𝑓−𝜌𝑘) ∙𝑔∙∆ℎ alakból kifejezve a manométer kitérésére
∆ℎ=
𝑝2 −𝑝1
(𝜌𝑚𝑓−𝜌𝑘) ∙𝑔=
200
(1000 −1) ∙10 = 0,02002𝑚= 20,02𝑚𝑚
értéket kapunk. Látható, hogy a 𝜌𝑚𝑓>>𝜌𝑘 miatti alhanyagolásunk jogos volt.
C) A diffúzor hatásfok értéke 𝜂𝑑𝑖𝑓𝑓=
∆𝑝𝑣𝑎𝑙ó𝑠
∆𝑝𝑖𝑑𝑒á𝑙𝑖𝑠
=
𝜌v2(v1−v2)
𝜌
2(v1
2−v2
2) =
200𝑃𝑎
250𝑃𝑎= 0,8 = 80%, ezzel a a BC idomot
diffúzorként értelmezve a diffúzor nyomásveszteségére ismert ∆𝑝𝑑𝑖𝑓𝑓
′
=
𝜌
2 (v1
2 −v2
2)(1 −𝜂𝑑𝑖𝑓𝑓) alakkal
ugyanarra az eredményre jutunk: ∆𝑝𝑑𝑖𝑓𝑓
′
=
𝜌
2 (v1
2 −v2
2)(1 −𝜂𝑑𝑖𝑓𝑓) = 50𝑃𝑎 (= ∆𝑝𝐵𝐶
′ )
A1
A2
p0
p0

g
levegő
víz
h
v1
v2

### Ábrák / képek

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_01.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_02.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_03.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_04.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_05.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_06.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_003_img_07.png)

---

## 4. oldal

4
2.PÉLDA (HIDRAULIKA)
A baloldali zárt, a vízfelszín fölött p1
nyomású tartályból 300 liter/perc állandó
térfogatárammal áramlik át víz a jobboldali
p0 nyomásra nyitott szabadfelszínű tartályba
egy vízszintes tengelyű, 50mm átmérőjű,
L=10m
hosszú,
hidraulikailag
simának
tekinthető csövön keresztül. A baloldali
tartályból
a
csőbe
való
belépés
veszteségmentes, a jobboldali tartályba való
belépés nem: ott egy 180 fokos végtelen rövid diffúzornak, azaz egy hirtelen keresztmetszet
növekedésnek (Borda-Carnot idomnak) tekinthető a csőcsatlakozás, a csőből a tartályba való
kilépés. A tartálybeli vízfelszínek emelkedési/süllyedési sebessége lehanyagolható (Atartály>>Acső).
Összenyomhatatlan közeg, stacioner áramlás.
ADATOK: víz=1000 kg/m3, víz=1,5·10-6 m2/s, p0=105Pa, g=10 N/kg
KÉRDÉSEK:
A) Számítsa ki a csőbeli áramlásra jellemző Reynolds-számot és a csősúrlódási tényezőt!
B) Mekkora (p1– p0) túlnyomást szükséges biztosítani ehhez az áramlási állapothoz?
C) Mekkora lenne a csősúrlódási tényező és a (p1–p0) túlnyomás, ha a cső belső falának átlagos
érdesség magassága 0,1mm lenne? Kérem, jelölje a Moody-diagramba a leolvasáshoz használt
segédvonalakat!
MEGOLDÁS
A) Áramlási sebesség: vcső=qV/Acső= (300 lit/perc ) / (Acső) = 2,546479 m/s
   Reynolds-szám:
Re𝑑= v𝑐𝑠ő ∙𝑑𝑐𝑠ő
𝜈𝑜𝑙𝑎𝑗
= 84883
  Mivel Red>Rehatár, így turbulens az áramlás a hidraulikailag sima csőben, tehát a csősúrlódási tényező számítható a
Blasius-formula alapján, mivel 2300<Re<200000:
𝜆= 0,316
√𝑅𝑒
4
= 0,01851324
B) A csőszakasz p’ nyomásveszteségét figyelembe vevő veszteséges Bernoulli-egyenlet a baloldali és a jobboldali
tartály vízfelszíneinek egy-egy pontja közötti áramvonalon:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝′
𝑛
𝑖=1

A két vízfelszín közötti áramvonalon a feltételek szerint két veszteséget kell figyelembe vennünk, a csősúrlódási
veszteséget (minden ismert már az a) részből) és a kilépési veszteséget, melyre 𝜁𝑘𝑖=1 ismert.
∑∆𝑝′
2
𝑖=1
= ∆𝑝𝑐𝑠ő
′
+ ∆𝑝𝑘𝑖
′ = 𝜌
2 v𝑐𝑠ő
2
𝑙𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő + 𝜌
2 v𝑘𝑖
2 𝜁𝑘𝑖
A tartály vízfelszín lesüllyedési sebessége elhanyagolható (v1=0).
Állandó csőkeresztmetszet miatt vcső=vki ismert.
A csőtengelyben vesszük fel a z=0m referenciaszintet, akkor z1=1,2m és z2=0,8m ismert.
Rendezhető a keresett túlnyomásra:
(𝑝1 −𝑝0) = 𝜌∙𝑔∙(𝑧2 −𝑧1) + 𝜌
2 v𝑐𝑠ő
2
𝑙𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő + 𝜌
2 v𝑘𝑖
2 𝜁𝑘𝑖
(𝑝1 −𝑝0) = −4000 + 12005 + 3242 = 11247 𝑃𝑎
C)Előírtuk a térfogatáramot, így érdes cső esetén a Re-szám értéke nem változik, de a Moody-diagramból kell a
d/k=50/0,1=500 értékre leolvasva a csősúrlódási tényezőt, melyre 0,023 értéket kapunk. Ezért a csősúrlódás
nyomásveszteség tag értéke változik: 12005 Pa helyett 14914,5Pa érdes cső esetén, így érdes cső esetére az áramlási
állapothoz (előírt térfogatáramhoz) az a) pontban kiszámoltnál nagyobb (p1-p0) túlnyomás szükséges:
(𝑝1 −𝑝0) = −4000 + 14914,5 + 3243 = 14157,5𝑃𝑎

### Ábrák / képek

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_004_img_01.png)

---

## 5. oldal

5
3.PÉLDA (HIDRAULIKA)
   A csoport                                               B csoport
Az ábrán vázolt kenő-berendezésnek a csővégen:
vki, „A”csoport=0,08m/s

vki, „B” csoport=0,05m/s
előírt állandó sebességet kell biztosítania. Az olajtartály szabad
folyadékfelszíne a p0=105Pa nyomásra nyitott. A cső áramlási
veszteség szempontjából egyenes csőnek tekinthető, a
tartályból csőbe belépés vesztesége elhanyagolható.
FELTÉTELEK: stacioner áramlás, =áll., =áll., Atartály>>Acső
ADATOK:
olaj=800kg/m3; olaj=10-4kg/(m·s); L=10m, d=1mm, g=10N/kg
KÉRDÉSEK:
A)Számítsa ki a Reynolds-szám (Re), a csősúrlódási tényező () és a cső nyomásveszteségének
értékét! (p’cső)!
B)Milyen h magasságba helyezzük a tartályt, hogy ekkora h magasságkülönbség esetén a fenti
előírást biztosítani tudjuk?
MEGOLDÁS
A)Számítsa ki a Reynolds-szám (Re), a csősúrlódási tényező () és a cső nyomásveszteségének
értékét! (p’cső)!

𝑅𝑒= v0 ∙𝑙0 ∙𝜌
𝜇
= v𝑐𝑠ő ∙𝑑𝑐𝑠ő ∙𝜌
𝜇
= v𝑐𝑠ő ∙𝑑𝑐𝑠ő
𝜈

„A” csoport:

„B” csoport:
Re=640 (tehát lamináris áramlás)

Re=400 (tehát lamináris áramlás)
𝝀=
𝟔𝟒
𝑹𝒆=0,1

𝝀=
𝟔𝟒
𝑹𝒆=0,16
∆𝑝𝑐𝑠ő
′
=
𝜌
2 v2 𝑙
𝑑𝜆=2560Pa

∆𝑝𝑐𝑠ő
′
=
𝜌
2 v2 𝑙
𝑑𝜆=1600Pa

B)Milyen h magasságba helyezzük a tartályt, hogy ekkora h magasságkülönbség esetén a fenti
előírást biztosítani tudjuk?
A tartály olajfelszín („1”) és a kilépő keresztmetszet („2”) közötti áramvonalon a p’
nyomásveszteséget (súrlódási veszteséget) figyelembe vevő kibővített, ún. veszteséges Bernoulli-
egyenlet az alábbi alakban írható:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + 𝜌
2 v2
2 𝑙
𝑑𝜆

Itt p0=p1=p2, és a tartály folyadékfelszín lesüllyedése Atartály>>Acső feltétel miatt elhanyagolható:
v10m/s. Ezzel kapjuk:

𝜌∙𝑔∙(𝑧1 −𝑧2) = 𝜌
2 v2
2(1 + 𝑙
𝑑𝜆)
A keresett mennyiség a h=z1-z2, minden mást ismerünk, tehát h-ra rendezhető:
ℎ=
𝜌
2 v2
2(1 + 𝑙
𝑑𝜆)
𝜌∙𝑔
= v2
2
2𝑔(1 + 𝑙
𝑑𝜆)

„A” csoport:

„B” csoport:

hA=0,32032 m

hB= 0,200125 m

h=?
d
L
vki
p0
g
olaj

### Ábrák / képek

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_01.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_02.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_03.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_04.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_05.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_06.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_005_img_07.png)

---

## 6. oldal

6
4.PÉLDA (HIDRAULIKA)
Egy megmunkálógép olajkenőrendszerének állandó d=1mm átmérőjű és L=2m hosszú vékony csöve
végén az olaj a p0=105Pa nyomású munkatérbe áramlik ki. A szállított kenőolaj mennyiségére az
óránkénti 4 deciliter az előírt érték. A vizsgált csőszakasz eleje („1”) és a csővég („2”) között z=z2-
z1=1m magasságkülönbség van. Az olajcső hidraulikailag sima, egyenes csőnek tekinthető.
FELTÉTELEK: stacioner áramlás, =áll., =áll.
ADATOK: olaj=800kg/m3; olaj=10-4kg/(m∙s); g=10N/kg
KÉRDÉSEK:
A)Számítsa ki a csőbeli Reynolds-szám, csősúrlódási tényező és nyomásveszteség értékét!
B)Mekkora túlnyomás szükséges az olajcső vizsgált szakaszának „1” pontjában? p=p1-p2=?
MEGOLDÁS
A)Számítsa ki a csőbeli Reynolds-szám, csősúrlódási tényező és nyomásveszteség értékét!
A térfogatáram:

qV= 4dl/1h=0,0004m3/3600s=1,11∙10-7 m3/s
A csőátmérő:

d=1mm=0,001m
A csőkeresztmetszet:
Acső=d2/4=7,85398∙10-7 m2
A csőbeli átlagsebesség:
vcső=qV/Acső=0,14147106m/s
Reynolds-szám:

𝑅𝑒=
v0∙𝑙0∙𝜌
𝜇
=
v𝑐𝑠ő∙𝑑∙𝜌
𝜇
= 1132
Tehát Re=1132 alapján az áramlás lamináris, mivel Re-szám kisebb a határ Reynolds-számnál.
(Re<Reh=2300)
A csősúrlódási tényező:
𝜆𝑙𝑎𝑚=
64
𝑅𝑒=0,0565488667 (≈0,0565)
A nyomásveszteség:
∆𝑝𝑐𝑠ő
′
=
𝜌
2 v2 𝑙
𝑑𝜆 =905Pa

B)Mekkora túlnyomás szükséges az olajcső vizsgált szakaszának „1” pontjában? p=p1-p2=?
A veszteséges taggal kibővített Bernoulli-egyenlet a csővégek között:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + 𝜌
2 v2
2 𝑙
𝑑𝜆
𝑝1 −𝑝2 = 𝜌∙𝑔∙(𝑧2 −𝑧1) + 𝜌
2 v2
2 𝑙
𝑑𝜆
A keresett nyomáskülönbség:
𝑝1 −𝑝2 = 800 ∙10 ∙(1) + 905 = 8905𝑃𝑎

---

## 7. oldal

7
5.PÉLDA (HIDRAULIKA)

A víz áramlik a vizsgált csővezeték „1” és „2” pontjai között: az „1” keresztmetszetben az víz sebessége
v1=10m/s. A „2” csővégi pontban a víz a szabadba (p0=105Pa) áramlik ki. Az „A” és „B” jelű csőszakaszok között
egy Tolózár=3 veszteségtényezőjű tolózár, a „B” és „C” jelű szakaszok között egy Diffúzor=70% hatásfokú
diffúzor van. A csőszakaszok hosszúsága (LA, LB, LC) és a szakaszokra jellemző csősúrlódási tényező (A, B, C)
értékek az ábrán láthatók. A csőátmérők adottak: dA=dB=50mm és dC=100mm.
FELTÉTELEK:
=állandó (0), vízszintes csőtengely, stacioner áramlás, összenyomhatatlan közeg
ADATOK:
víz = 1000 kg/m3; víz = 0,001 kg/(ms)
KÉRDÉSEK:
A) Számítsa ki az csőszakasz „1” és „2” pontjai közötti minden hidraulikai elem („A”, „B”, „C” egyenes
csőszakaszok, tolózár, diffúzor) nyomásveszteségét! ∆𝑝cső,A
′
=? ;  ∆𝑝cső,B
′
=?;  ∆𝑝cső,C
′
=?;  ∆𝑝Tolózár
′
=?;
 ∆𝑝Diffúzor
′
=?
B) Határozza meg, mekkora az „1” pontban a túlnyomás! (p1–p0)=?
MEGOLDÁS (a lap túloldalán is folytathatja)
A veszteséges taggal kibővített Bernoulli-egyenlet az „1” és „2” keresztmetszetek között:

𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝′
ahol
∑∆𝑝′ = ∆𝑝𝑐𝑠ő,𝐴
′
+ ∆𝑝𝑡𝑜𝑙ó𝑧á𝑟
′
+ ∆𝑝𝑐𝑠ő,𝐵
′
+ ∆𝑝𝑑𝑖𝑓𝑓ú𝑧𝑜𝑟
′
+ ∆𝑝𝑐𝑠ő,𝐶
′

a nyomásveszteség tagok kifejtve:
∑∆𝑝′ = 𝜌
2 v𝐴
2 𝐿𝐴
𝑑𝐴
𝜆𝐴+ 𝜌
2 v𝐴
2𝜁𝑇𝑜𝑙ó𝑧á𝑟+ 𝜌
2 v𝐵
2 𝐿𝐵
𝑑𝐵
𝜆𝐵+ 𝜌
2 (v𝐵
2 −v𝐶
2)(1 −𝜂𝐷𝑖𝑓𝑓) + 𝜌
2 v𝐶
2 𝐿𝐶
𝑑𝐶
𝜆𝐶

A folytonosság tétele (vA·AA=vB·AB=vC·AC) is érvényes az áramvonalon, így minden hidraulikai elem
nyomásvesztesége külön kiszámítható, majd rendezhető a keresett „1” pontbeli túlnyomásra.
𝑝1 −𝑝0 = 𝜌
2 v2
2 −𝜌
2 v1
2 + ∑∆𝑝′

v1=
10

m/s
DpcsőA=
125 000,0

Pa
p0=
100 000

Pa
DpcsőB=
125 000,0

Pa
dA=
0,050 m
DpcsőC=
7 812,5

Pa
dB=
0,050 m
DpT=
150 000,0

Pa
dC=
0,100 m
DpDIFF=
14 062,5

Pa
LA=
5 m
SZUM Dp=
421 875,0

Pa
LB=
5 m
LC=
10 m
(p1-p0)=
375 000,0

Pa
zetaT=
3
étaDiff=
0,7
lambdaA=
0,025
lambdaB=
0,025
lambdaC=
0,025
rho víz=
1 000

kg/m3
mű víz=
0,001

kg/m3
v2=
2,500

m/s
LA=5m
LB=5m
LC=10m
Tolózár=3
A=0,025
B=0,025
C=0,025
Diffúzor=0,7
Tolózár
Diffúzor
❶
❷
p0=105Pa

### Ábrák / képek

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_007_img_01.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_007_img_02.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_007_img_03.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_007_img_04.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_007_img_05.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_007_img_06.png)

---

## 8. oldal

8
6.PÉLDA (HIDRAULIKA)
Egy szivattyú nyomócsonkjához (legyen ez az „1” keresztmetszet) egy L=100m hosszú, dcső=60mm
állandó átmérőjű érdes (k=0,3mm) csővezeték csatlakozik, amely végén egy diff=80% hatásfokú
dki=100mm átmérőjű diffúzor van. A csőszakasz tartalmaz még 4db könyökidomot (egyenként
k=0,2) is. A diffúzorból víz a szabadba (p0=105Pa) áramlik ki. A kiáramlási keresztmetszet tengelye
3m-rel alacsonyabban, mint az „1” pontbeli csőtengely. A csővezetéken 68 m3/óra állandó
térfogatáramú vizet áramoltatunk.
FELTÉTELEK: 0; =áll.; =áll.; stac. áramlás.
ADATOK: víz=103kg/m3, víz=10-6m2/s, g=10N/kg.
KÉRDÉS: Mekkora a (p1-p0) túlnyomás a csővezeték elején, azaz a szivattyú nyomócsonkjánál lévő
„1” keresztmetszetben? (p1-p0)=? [Pa]
MEGOLDÁS
A térfogatáram 𝑞𝑉= 68𝑚3/ℎ= 0,0189𝑚3/𝑠 és a folytonosság tétele (𝑞𝑉= á𝑙𝑙. = v1 ∙𝐴1 = v2 ∙𝐴2) és a
kör keresztmetszetek (𝐴=
𝑑2𝜋
4 ) ismert átmérői alapján a csővezeték „1” és 2” keresztmetszetbeli
átlagsebességek (v1 ill. v2) kiszámíthatók.
A veszteséges taggal kibővített Bernoulli-egyenlet az „1” és „2” keresztmetszetek között, ahol a „2”
keresztmetszet a csővégi kilépő keresztmetszet:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝′
amelyben a jelen esetben ismert, hogy a szabadba nyílik a csővég (p2=p0=105Pa) és kiáramlási
keresztmetszet tengelye 3m-rel alacsonyabban, mint az „1” pontbeli csőtengely:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝0 + 𝜌
2 v2
2 + 𝜌∙𝑔∙(𝑧1 −3𝑚) + ∑∆𝑝′
ahol a nyomásveszteséget három hidraulikai elem található az áramvonal „1” és „2” végpontjai között:
∑∆𝑝′ = ∆𝑝𝑐𝑠ő,𝐼
′
+ 4 ∙∆𝑝𝑘
′ + ∆𝑝𝑑𝑖𝑓𝑓
′

a nyomásveszteség tagok kifejtve:
∑∆𝑝′ = 𝜌
2 v1
2 𝐿
𝑑𝑐𝑠ő
𝜆+ 4 ∙𝜌
2 v𝐴
2𝜁𝑘+ 𝜌
2 (v1
2 −v2
2)(1 −𝜂𝐷𝑖𝑓𝑓)
A csősúrlódási tényező a Reynolds-szám és a relatív érdesség értéke alapján a Moody diagramból
leolvasandó. Mivel egyéb paraméterrét ismerjük, így rendezhető a keresett „1” pontbeli túlnyomásra.

### Ábrák / képek

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_002_img_01.png)

---

## 9. oldal

9

7.PÉLDA (HIDRAULIKA)
A konfúzor vesztesége elhanyagolható.
Hidraulikailag sima csövek. Vízszintes
tengely. Jobboldal p0 nyomású szabadba
nyílik.
ADATOK:

KÉRDÉSEK:
a) Határozza meg a csövek  csősúrlódási tényezőinek értékeit, és az ’1’ pontbeli túlnyomást!


Pa
?
p
p
=
−
0
1

b) Határozza meg a csövek  csősúrlódási tényezőinek értékeit, és az ’1’ pontbeli túlnyomást akkor,
ha mindkét csatorna belső fali érdessége k=0,1mm értékű!

MEGOLDÁS
A két csőszakasz p’ súrlódási veszteségeit figyelembe vevő kibővített, ún. veszteséges Bernoulli-
egyenlet az alábbi alakban írható:
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝′
𝑛
𝑖=1

ahol
∑∆𝑝′
2
𝑖=1
= ∆𝑝𝑐𝑠ő,1
′
+ ∆𝑝𝑐𝑠ő,2
′
= 𝜌
2 v1
2 𝑙1
𝑑1
𝜆1 + 𝜌
2 v2
2 𝑙2
𝑑2
𝜆2
∆𝑝𝑐𝑠ő,1
′
=
𝜌
2 v1
2 𝑙1
𝑑1
𝜆1

∆𝑝𝑐𝑠ő,2
′
=
𝜌
2 v2
2 𝑙2
𝑑2
𝜆2
A folytonosság tételből (=áll. feltétel esetén qV=v·A=áll.) v2=8m/s.
v1=0,5 m/s

v2=8 m/s
Re1=1000 (lamináris)

Re2=4000 (turbulens)
a) SIMA CSŐRE
𝝀𝟏=
𝟔𝟒
𝑹𝒆=0,064

𝝀𝟐=
𝟎,𝟑𝟏𝟔
√𝑹𝒆
𝟒
=0,039735
Ezekkel a veszteséges Bernoulli egyenletet (p1-p0)ra rendezve kapjuk:
𝑝1 −𝑝0 = 𝜌
2 (v2
2 −v1
2) + 𝜌
2 v1
2 𝑙1
𝑑1
𝜆1 + 𝜌
2 v2
2 𝑙2
𝑑2
𝜆2
A keresett nyomáskülönbség:
𝑝1 −𝑝0 = 27094𝑃𝑎+ 1700𝑃𝑎+ 43232𝑃𝑎= 72026𝑃𝑎

a) ÉRDES CSŐRE
d1/k=20/0,1=200

d2/k=5/0,1=50
A Moody-diagramból:
Re1=1000 (lamináris)

Re2=4000 (turbulens)
𝝀𝟏=
𝟔𝟒
𝑹𝒆=0,064 (u.a)

𝝀𝟐≈𝟎, 𝟎𝟓𝟑 (diagramból)

A keresett nyomáskülönbség:
𝑝1 −𝑝0 = 27094𝑃𝑎+ 1700𝑃𝑎+ 57664𝑃𝑎= 86458𝑃𝑎

s/
m
10
m
/
kg
850
s/
m
5.0
v
2
5
3
1
−
=

=

=

### Ábrák / képek

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_009_img_01.png)

---

## 10. oldal

10

HIDRAULIKA – az iteráció menete
A  értéke csak iterációval határozható meg, ha nem ismert a Reynolds-szám (azaz ha
nem ismert a csőbeli áramlási sebesség, áramló folyadék mennyisége (térfogat- vagy
tömegárama) vagy pl. a csőátmérő.)
Az iteráció menete:
1. lépés
Érdemes első közelítésként az iteráció 1. lépésében ’=0,02 „középértéket”, mint kezdőértéket
felvéve a keresett ismeretlen vcső csőbeli áramlási sebesség vagy az ismeretlen dcső csőátmérő
1. közelítő értékét a veszteséges Bernoulli-egyenletből először paraméteresen kifejezni és
’=0,02 „középérték” behelyettesítésével a keresett ismeretlent meghatározni.
2. lépés
Fentiek alapján a Reynolds-szám első iterációs lépésben kiszámolt értéke (jelölje Re’) az 1. lépés
eredménye alapján már meghatározható. Majd ezzel az iteráció 2. lépéseként a csősúrlódási
tényező ’’ második közelítő értékét (az 1. oldalon lévő táblázat szerint vagy képlettel vagy
diagramból leolvasva) meghatározni és ezzel a keresett áramlási sebesség vagy ismeretlen
csőátmérő 2. közelítő értékét a veszteséges Bernoulli-egyenletből ismét meghatározni.
A fenti iterációs eljárást annyiszor ismételjük, ameddig az iterációs lépések közötti eltérés (pl.
=k - k-1) értéke pl. 1% alá nem csökken. Ezen eljárás gyorsan konvergál, tipikusan
legfeljebb a 3. iterációs lépésre 1% alatti eltérésű eredményt ad.

8.PÉLDA (HIDRAULIKA – iterációra példa)
A szabadfelszínű tartályból (H=20m) víz
áramlik ki az érdes falú (k=0,2mm) és L=300m
hosszú csővezetéken és az azt követő,
veszteségmentes
konfúzoron
keresztül.
Stacionárius állapot. A tartályból csőbe
belépést tekintse veszteségmentesnek!
ADATOK:
p0   = 105Pa
víz= 1000 kg/m3
s
/
m
10
3.1
2
6
víz
−

=


g = 10 N/kg
KÉRDÉSEK:
a)Határozza meg a csövön kifolyó víz térfogatáramát a megadottak (érdes cső) esetén! (
?
qV =
)
FIGYELEM: ITERÁCIÓS FELADAT: kiindulásul pl. ’=0,02 vehető!
b) Határozza meg a csövön kifolyó víz térfogatáramát de hidraulikailag sima cső esetén!
FIGYELEM: ITERÁCIÓS FELADAT: kiindulásul pl. ’=0,02 vehető!
MEGOLDÁS
A csőszakasz p’ veszteségét figyelembe veszteséges Bernoulli-egyenlet vízfelszín és kifolyás
keresztmetszete között:
𝑝0 + 𝜌
2 v𝑡
2 + 𝜌∙𝑔∙𝑧𝑡= 𝑝0 + 𝜌
2 v𝑘𝑖
2 + 𝜌∙𝑔∙𝑧2 + ∑∆𝑝′
𝑛
𝑖=1

ahol csak a 300m hosszú csőnek van súrlódási vesztesége:
∑∆𝑝′
1
𝑖=1
= ∆𝑝𝑐𝑠ő
′
= 𝜌
2 v𝑐𝑠ő
2
𝑙𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő
Mivel az áramvonalunk a csővégi kiáramlási keresztmetszetig tart és a csővégi és a csőbeli áramlási sebesség
eltérő, így célszerű a  meghatározásához szükséges csőbeli Reynolds-szám miatt a vcső-re rendezni az
egyenletet olyan alakra, ahol csak  lesz az ismeretlen.
𝜌∙𝑔∙(𝑧𝑡−𝑧2) = 𝜌
2 v2
2 + 𝜌
2 v𝑐𝑠ő
2
𝑙𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő
𝜌∙𝑔∙𝐻= 𝜌
2 v𝑐𝑠ő
2
((𝑑𝑐𝑠ő
𝑑𝑘𝑖
)
2
+ 𝑙𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő)

### Ábrák / képek

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_010_img_01.png)

---

## 11. oldal

11
v𝑐𝑠ő = √
2 ∙𝑔∙𝐻
(𝑑𝑐𝑠ő
𝑑𝑘𝑖
)
4
+ 𝑙𝑐𝑠ő
𝑑𝑐𝑠ő
𝜆𝑐𝑠ő
= √
400
(16 + 300
0,2 𝜆1)
= √
400
(16 + 1500 ∙𝜆1)

a)
1.iterációs lépés
Első közelítésként ’=0,02 induló értéket behelyettesítve a csőbeli sebességre v𝑐𝑠ő
′
=
2,94884𝑚/𝑠 adódik. Ezzel Re’=456668. Turbulens áramlás érdes csőben.

2.lépés
A d/k=200/0,2=1000 érték és Re’ alapján a Moody-diagramból leolvasható ’’≈0,021.
Ezzel v𝑐𝑠ő
′′
= 2,90191𝑚/𝑠. Ezzel Re’’=446447.

3.lépés
Mivel a diagramból ugyanazon d/k=200/0,2=1000 relatív érdesség mellett Re’’<Re’
kisebb Reynolds-számon a csősúrlódási tényező kissé nagyobb: a leolvasás nehéz, de
’’’≈0,0215 vehető. Ezzel v𝑐𝑠ő
′′′ = 2,87926𝑚/𝑠. Re’’’=442964. Ez már ~<1% eltérés, nem
iterálunk tovább, leolvassuk a végleges (bekonvergált) csősúrlódási tényező értékét
Re’’’ alapján: ’’’’≈0,02155, és ezzel a v𝑐𝑠ő
′′′ = 2,87703𝑚/𝑠, így qV=vcsőAcső=0,0903845
m3/s=325,4 m3/h.

b) Sima cső esetén az iteráció menete az a) résszel azonos, de kicsit egyszerűbb a
dolgunk: a Blasius-képletet használhatjuk a 2. lépésben, ha 2300<Re<2·105, vagy a
diagramból leolvassuk -t ha 2·105<Re<107. Az iterációs lépések számát az határozza
meg, hogy két lépés közötti eltérés 1%-nál mikor válik kisebbé.

---

## 12. oldal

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
értékét. Tegyük ezt meg és nézzük meg a különbséget!

---

## 13. oldal

13

A B) csoport esetén a Moody-diagramból leolvasással kapott csősúrlódási tényezője: 𝜆𝑡𝑢𝑟𝑏≈0,015,
tehát a Blasius-formulával kapottnál nagyobb érték.

B)Számítsa ki a csősúrlódás nyomásveszteségének értékét! (p’cső)!
A Blasius képlet alapján számított nyomásveszteség értékek:
„A” csoport:

„B” csoport:
∆𝑝𝑐𝑠ő
′
=
𝜌
2 v2 𝑙
𝑑𝜆 = 310Pa

∆𝑝𝑐𝑠ő
′
=
𝜌
2 v2 𝑙
𝑑𝜆 = 500Pa
Számoljuk ki a nyomásveszteséget a B) csoport esetén a Moody-diagramból leolvasott csősúrlódási
tényezőkkel is!
A leolvasás alapján kapott nyomásveszteség érték a B) csoportra:

„B” csoport:

∆𝑝𝑐𝑠ő
′
=
𝜌
2 v2 𝑙
𝑑𝜆 = 625Pa

### Ábrák / képek

![Ábra – 13. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_002_img_01.png)

---

## 14. oldal

14
10.PÉLDA (HIDRAULIKA) -nem kör keresztmetszetű vezeték
Egy
A=ab
téglalap
keresztmetszetű,
hidraulikailag simának tekinthető, L=30m
hosszú
vízcsatorna
csatlakozik
egy
tartályhoz,
melyben
a
teljes
keresztmetszetet
kitöltve
vcsat=1,5m/s
átlagsebességgel
áramlik
a
víz
(=1000kg/m3; =10-6m2/s). A vízcsatorna
tengelye vízszintes. A szabadba a csővégi,
veszteségmentes
konfúzoron
(Aki=A/2)
keresztül áramlik ki a víz.
FELTÉTELEK: stacioner áramlás, =áll.,
=áll. At>>A; At>>Aki; k→0; a tartályból csatornába belépés veszteségmentes.
ADATOK: p0=105Pa, H=1m; a=60mm; b=40mm; k→0 (hidraulikailag sima belső fal)
KÉRDÉSEK:A)Számítsa ki a vízcsatorna egyenértékű átmérőjét, a Reynolds-számot, a csősúrlódási
tényező és a nyomásveszteség értékét!
B)Mekkora pt tartálynyomást kell ehhez az áramlási állapothoz biztosítani?
MEGOLDÁS
A) Számítsa ki a vízcsatorna egyenértékű átmérőjét, a Reynolds-számot, a csősúrlódási tényező és
a nyomásveszteség értékét!
Ismert vcsat=1,5 m/s alapján a folytonosság tétele (vcsat∙A= vki∙Aki) és Aki=A/2 ismeretében vki=3m/s
kiszámolható.
A de egyenértékű átmérő számítható a 𝑑𝑒=
4∙𝐴∎
𝐾∎
 kifejezés alapján.
de=4∙(0,06∙0,04)/(2∙ (0,06+0,04))=0,048m=48mm
A Reynolds-szám a csatornában:
𝑅𝑒= v0 ∙𝑙0 ∙𝜌
𝜇
= v𝑐𝑠𝑎𝑡∙𝑑𝑒∙𝜌
𝜇
= v𝑐𝑠𝑎𝑡∙𝑑𝑒
𝜈
= 72000
Re=72000 (turbulens áramlás, mivel Re>Reh=2300)
A csősúrlódási tényező:
𝜆𝑡𝑢𝑟𝑏=
0,316
√𝑅𝑒
4
=0,019290965 (≈0,0193)
A nyomásveszteség:
∆𝑝𝑐𝑠𝑎𝑡
′
=
𝜌
2 v2 𝑙
𝑑𝜆 =13564Pa

B) Mekkora pt tartálynyomást kell ehhez az áramlási állapothoz biztosítani?
A veszteséges taggal kibővített Bernoulli-egyenlet a vízfelszín (pt) és kiáramlási keresztmetszet (p0)
pontjai között (vízfelszínen v10, csővégen vki=3 m/s):
𝑝1 + 𝜌
2 v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌∙𝑔∙𝑧2 + 𝜌
2 v2
2 𝑙
𝑑𝜆
𝑝𝑡−𝑝0 = 𝜌
2 v2
2 + 𝜌∙𝑔∙(𝑧2 −𝑧1) + 𝜌
2 v2
2 𝑙
𝑑𝜆
A keresett nyomáskülönbség:
𝑝1 −𝑝2 = 1000
2
32 + 1000 ∙10 ∙(0 −1) + 13564 = 8064𝑃𝑎

pt
p0
vki
H
   A=ab
vcsat
L
Aki

### Ábrák / képek

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_010_img_01.png)

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_014_img_01.png)

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_014_img_02.png)

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_014_img_03.png)

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_014_img_04.png)

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_014_img_05.png)

![Ábra – 14. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_12-13gyak_2026o_peldak/page_014_img_06.png)
