# Áramlástan tételek kivonatoló csomag – 2. rész ([5, 6, 7, 8])

## 5. tétel: Hidrosztatika alapegyenlete és erőterek
- **Kötelező levezetés:** nem
- **Vizsgagyakoriság:** 31/31 vizsgasor, 25/25 fakZH
- **Hivatalos kérdés:** Írja fel a hidrosztatika alapegyenletét és ismertesse a tagok jelentését, fizikai alapelvet és érvényességi feltételeket. Mutassa meg az egyenlet megoldását összenyomhatatlan közegre! Erőterek jellemzése (térerősségvektor, skalár potenciál), térerősségvektor és a folyadékfelszín ill. nyomásgradiens kapcsolata.

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E020) eloadas.md` – 30. oldal
1.
Dr. Suda Jenő Miklós
30
1.3.4. Erőterek
„g”: Nehézségi erőtér térerősség vektora:
„t”: Tehetetlenségi erőtér térerősség vektora:
„c”: Centrifugális erőtér térerősség vektora:
(x irányban a gyorsulással gyorsuló folyadék)
(tengely körül r sugáron  szögsebességgel forgó folyadék)
A „t” és „c” erőterek együttmozgó („t”: együttgyorsuló; „c”: együttforgó) relatív
koordinátarendszerben értelmezettek!
A következő fejezetben (1.4.4) majd bevezetjük az erőtér potenciál fogalmát,
és a potenciálfüggvényt (U, skalár) is definiáljuk, mely egyszerűsíteni fogja a
kezelésmódot, hiszen az U skalár potenciál segítségével a térerősségvektor
helyettesíthető a skalár U függvény hely szerinti megváltozásával.
𝑔𝑔= −𝑔𝑔∙𝑘
𝑔𝑡= −𝑎∙𝑖
𝑔𝑐= 𝑟∙𝜔2
(z irányban gg gyorsulással gyorsuló folyadék)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_030_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E020) eloadas.md` – 71. oldal
1.
Dr. Suda Jenő Miklós
71
1.4.4. Vektorterek potenciálja 𝑔= −grad𝑈
erőtér:
nehézségi
tehetetlenségi
centrifugális
térerősség-
vektor (gi):
𝑔𝑔= −𝑔𝑔𝑘
𝑔𝑡= −𝑎∙𝑖
𝑔𝑐= 𝑟𝜔2
potenciál-
függvény
(Ui):
𝑈𝑔𝑧=
= 𝑔𝑔∙𝑧+ 𝑘𝑜𝑛𝑠𝑡.
𝑈𝑡𝑥=
= 𝑎∙𝑥+ 𝑘𝑜𝑛𝑠𝑡.
𝑈𝑐𝑟=
= −𝑟2𝜔2
2
+ 𝑘𝑜𝑛𝑠𝑡.
nyomás-
különbség
(p ~ U):
∆𝑝= 𝑝2 −𝑝1 =
=𝜌∙𝑔𝑔∙(𝑧1 −𝑧2)
∆𝑝= 𝑝2 −𝑝1 =
=𝜌∙𝑎∙(𝑥1 −𝑥2)
∆𝑝= 𝑝2 −𝑝1 =
=
𝜌∙𝜔2
2 (𝑟2
2 −𝑟1
2)
Az 𝑈 erőtér potenciál skalár mennyiség – így matematikailag egy „kényelmes” mennyiség.
Az adott erőtér 𝑈 potenciálfüggvényét a 𝑔= −grad𝑈 integrálással kapjuk. Az integrálási
konstansok a koordinátarendszer origójának megválasztásával kinullázhatók. (z=0m, x=0m
ill. r=0m esetén a konst.=0, 𝑈i 0 = 𝑈0 = 0). Több erőtér együttes fennállása esetén az
eredő erőtér térerősségvektora 𝑔𝑒= 𝑔g + 𝑔𝑡+ 𝑔𝑐 alakú, az 𝑈𝑒 eredő potenciálfüggvény
pedig 𝑈𝑒= 𝑈𝑔+ 𝑈𝑡+ 𝑈𝑐 alakú.
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E020) eloadas.md` – 25. oldal
1.
Dr. Suda Jenő Miklós
25
1.2 A folyadékok néhány tulajdonsága, az ideális folyadék fogalma
CSEPPFOLYÓS
LÉGNEMŰ
Molekulák közti távolság?
KICSI (≅𝑑0)
NAGY (≅10 ∙𝑑0)
Molekulák közti erő szerepe?
NAGY (→szabad
folyadékfelszínt képez)
KICSI (→kitölti a
rendelkezésre álló teret
Nyomásnövekedés hatása a
térfogatra?
KICSI (→p=1000bar okot -
5% térfogatváltozást)
NAGY (→T=áll. esetén a V
térfogat 1/p-vel arányos)
A viszkozitás forrása?
Molekulák közti vonzóerő
Molekulák hőmozgása miatti
impulzuscsere
A viszkozitás a hőmérséklet
növekedésével?
CSÖKKEN
NŐ
A viszkozitás a nyomástól?
NEM FÜGG
NEM FÜGG
A dinamikai viszkozitás
számítása?
𝜇= 𝜇0 ∙𝑒
𝑇𝐴
𝑇+𝑇𝐵
−
𝑇𝐴
𝑇0+𝑇𝐵
Víz közegre 1 bar nyomás esetén:
𝑇0 = 273,16𝐾
𝜇0 = 1,793 ∙10−3 𝑘𝑔
𝑚∙𝑠
𝑇𝐴= 506𝐾
𝑇𝐵= −150𝐾
𝜇= 𝜇0 ∙𝑇0 + 𝑇𝑆
𝑇+ 𝑇𝑆
∙
𝑇
𝑇0
3/2
Levegő közegre 1 bar nyomás esetén:
𝑇0 = 273,16𝐾
𝜇0 = 17,1 ∙10−6 𝑘𝑔
𝑚∙𝑠
𝑇𝑆= 122𝐾
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E020_eloadas/page_025_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E060) eloadas.md` – 61. oldal
Összefoglalás
-
Hidrosztatika alapegyenlete
-
Erőtér és folyadékfelszín kapcsolata
-
Példák: gg, gt, gc (gyorsuló kocsi, forgó tartály)
-
Izotermikus atmoszféra (áll.)
-
Bernoulli-egyenlet stacioner és instacioner
áramlásokra (Venturi-mérő, kiáramlás tartályból)
-
Áramlástechnikai gépek
-
Axiális és radiális ventilátorok, jelleggörbe
-
Euler-turbinaegyenlet
Dr. Suda Jenő Miklós
61
7.
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E010) eloadas.md` – 57. oldal
ÁRAMLÁSTAN tantárgy tematikája
Miről lesz szó a félév során?
➢ áramlástan= „folyadékok mechanikája” (Fluid Mechanics / Fluid Dynamics, Fluidmechanik / Strömungslehre)
➢ közeg = folyadék (folyékony v. gáz halmazállapotú közegek, legtöbbször víz v. levegő)
➢ valós és ideális közegek tulajdonságai
➢ álló és mozgó folyadékok leírása
➢ 1, 2, 3 dimenzió kezelése, t [s] időálló (stacioner) ill. időben változó (instacioner) folyamatok
➢ koordináta-rendszer: (x,y,z) ill. (r,); abszolút ill. relatív rendszerből való megfigyelés
➢ műveletek fizikai mennyiségekkel, egyenletek kezelése: általános (matematikai) alapok
➢ skalár (p, T, ) és vektor (v, g) mennyiségek megváltozása pl. (p, T,  Dv, )
➢ folyadékmozgást leíró mozgásegyenletek (Euler-, Bernoulli-, Navier-Stokes-egyenlet)
➢ cél: térben (1-2-3 D) ill. időben állandó (stac.) ill. változó (instac.) jellemzők meghatározása,
➢ nyomás, -különbség : p(x,y,z,t); p                    (pl. jármű homlokfal, toronyház homlokzatok)
➢ sebességmegoszlás v (x,y,z, t), gyorsulás, impulzus  (pl. alagútszellőzés, hófogórács)
➢ közegről a testre ható erő (szélturbina, szárny), testről a közegre ható erő (ventilátor)
➢ mérnöki mennyiségek: qv [m3/s] térfogatáram, qm [kg/s] tömegáram, testre ható
ellenállás- és felhajtóerők: Fe [N] , Ff [N]; M [Nm] nyomaték, P [W] teljesítmény stb.
Dr. Suda Jenő Miklós
57
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E010_eloadas/page_004_img_01.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 4. oldal
5

Feladatok
124

3.4. lecke
Az Euler-egyenlet természetes koordináta-rendszerben   M: 1F + 5V
3.4.1.pont
A természetes koordinátarendszerben felírt komponensegyenletek
125
K.3.4.1., K.3.4.2., K.3.4.3., K.3.4.4., K.3.4.5.,
K.3.4.6., T.3.4.1., P.3.4.1.
B5, B3, F, É, J,
3.4.2. pont
Alkalmazások
129
T.3.4.2., KZ.3.2.
B5, B3, F,

Feladatok
132

Fejezetzáró feladatok
133

Megoldások
135

4. Fejezet
Alkalmazások
139

4.1. lecke
Hidrosztatika, gyorsuló tartály   M: 3F
4.1.1.pont
A hidrosztatika alapegyenlete
142
K.4.1.1., K.4.1.2., T.4.1.1., T.4.1.2., T.4.1.4.,
KZ.4.1., TZ.4.5., P.4.1.1.
B5, B3, F,
4.1.2. pont
Nyomás változása tartályban
143
K.4.1.3., K.4.1.4., T.4.1.3., P.4.1.2., P.4.1.3.
B5, B3, F,
4.1.3. pont
Az erőtér és a folyadékfelszín helyzete
145
K.4.1.5., KZ.4.2.
B5, B3*, F,

Feladatok
146
* csak az elv és a következtetések

4.2. lecke
Kémény statikus huzata, függőleges gázvezeték, gyorsuló kocsi és forgó edény   M: 13F
4.2.1.pont
A statikus huzat számítása
148
T.4.2.3., KZ.4.4., P.4.2.3., P.4.2.5.
B5, B3, F,
4.2.2. pont
Függőleges gázvezeték
150
T.4.2.2.
B5, B3, F
4.2.3. pont
Gyorsuló kocsi, forgó edény
151
K.4.2.1., K.4.2.2., T.4.2.1., T.4.2.4., KZ.4.3.,
P.4.2.1., P.4.2.2., P.4.2.7. - 13.
B5, F,

Feladatok
155

4.3. lecke
Nyomásváltozás forgó edényben, a Venturi-cső   M: 10F
4.3.1.pont
A nyomás változása forgó edényben
157
K.4.3.1., T.4.3.1., T.4.3.2., TZ.4.1., TZ.4.2.,
TZ.4.3., P.4.3.2. - 5., P.4.3.7.
B5, F,
4.3.2. pont
Térfogatárammérés Venturi-csővel
160
K.4.3.2., K.4.3.3., P.4.3.1., P.4.3.6., P.4.3.8. -
10.
B5, F,

Feladatok
163

4.4. lecke
Kiömlés tartályból, izotermikus atmoszféra   M: 18F
4.4.1.pont
Kiömlés tartályból
166
K.4.4.1., K.4.4.3., T.4.4.2., KZ.4.5., P.4.4.2.-
15., P.4.4.18
B5, F,
4.4.2. pont
Az izotermikus atmoszféra
171
K.4.4.2., T.4.4.1., TZ.4.4

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 3. oldal
4
2.1.2. pont
Stacionárius és instacionárius áramlások
60
K.2.1.1., T.2.1.1., T.2.1.2.T.2.1.3., TZ.2.3.,
TZ.2.5., TZ.2.7.
B5, B3, F, É, J,
2.1.3. pont
Az áramlások szemléltetése
63
K.2.1.2.
B5, B3, F, É, J,

Feladatok
69

2.2. lecke
A potenciálos örvény   M: 3F + 2V
2.2.1.pont
Az örvény áramképe
71
KZ.2.5., P.2.2.2.
B5, B3* F
2.2.2.pont
A sebességtér rotációja
72
KZ.2.1., P.2.2.3.
B5, B3, F
2.2.3.pont
A potenciálos örvény sebességtere
74
K.2.2.1., T.2.2.1., P.2.2.1.
B5, F
2.2.4.pont
A sebességi potenciál
75
T.2.2.2., KZ.2.2.
B5, F,

Feladatok
76
* csak a síkáramlás definíciója
2.3. lecke
A kis folyadékrész mozgása, a Laplace differenciálegyenlet   M: 1V
2.3.1.pont
A deriválttenzor felbontása
78
K.2.3.2., TZ.2.1.
B5, F, M,
2.3.2.pont
A folyadékhasáb mozgása, deformációja
79
K.2.3.1.
B5, F, M,
2.3.3.pont
A Laplace-differenciálegyenlet
80
K.2.3.3.
B5, F,

Feladatok
81

2.4. lecke
A folytonosság (kontinuitás) tétele   M: 5F
2.4.1.pont
A folytonosság tétele
82
K.2.4.2., K.2.4.4., T.2.4.1., T.2.4.2., KZ.2.4.,
KZ.2.6., T.Z.2.2., TZ.2.4., TZ.2.8.
B5, B3*, F
2.4.2.pont
A folytonosság tételének alkalmazása áramcsőre
84
T.2.4.3., KZ.2.3., TZ.2.6., P.2.4.2., P.2.4.4.
B5, B3, F, É, J,
2.4.3.pont
Átlagsebesség és térfogatáram számítás csőben
85
K.2.4.1., P.2.4.3., P.2.4.5.
B5, B3, F,
2.4.4.pont
Jellemzők lokális és konvektív megváltozása
86
K.2.4.3.
B5, B3**,F,
2.4.5.pont
Az áramfüggvény
88
T.2.4.3., T.2.4.4., KZ.2.2.
M

Feladatok
91
  * csak a levezetés végeredménye, ** csak az alapgondolatok

Fejezetzáró feladatok
93

Megoldások
96

3. Fejezet
Az Euler-egyenlet és a Bernoulli-egyenlet
99

3.1. lecke
A folyadékrészek gyorsulása   M: 2F + 1V
3.1.1.pont
A folyadékrész lokális és konvektív gyorsulása
101
K.3.1.1., K.3.1.3., T.3.1.1., P.3.1.1.
B5, B3*, F,  É*, J*,
3.1.2. pont
A konvektí

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_04gyak_2026o_peldak.md` – 5. oldal
PÉLDA (hidrosztatika, nehézségi és tehetetlenségi erőtér együtt)
Egy L=10m hosszú, H=5m
magas,
felül
nyitott
(p0=105Pa) tartálykocsit
h=2m
magasságig
víz
(víz=1000kg/m3) tölt ki.
A
nyugalmi
vízfelszín
vízszintes.
ADATOK:
g=10N/kg
ideális közeg
KÉRDÉSEK:
A) Mekkora a
gyorsulással kell
mozgatni a
tartálykocsit vízszintes
irányban, hogy az elmozduló folyadékfelszín éppen elérje a „C” pontot? a=?
B) Rajzolja be a gyorsuló folyadék felszínének alakját az ábrába!
C) Rajzolja be az ábrába a gyorsuló folyadékban a gradp vektort!
D) Az ábrán látható „B” pont a tartálykocsi hossza mentén középen, a tartály alján helyezkedik
el. Az A) kérdésben kiszámolt gyorsulás esetén számolja ki a „B” pontbeli nyomás értékét!
pB=? [Pa]
E) Számolja ki az „A” pontbeli nyomás értékét!
F) Számítsa ki, hogy mekkora az „A” pontbeli túlnyomás a „C” ponthoz képest! pA-pC=? [Pa]
A)Két erőtér van jelen a gyorsuló kocsihoz rögzített relatív rendszerben. Az eredő erőtér
térerősségvektora: ge= gg+ gt. Az eredő erőtér potenciál: Ue=Ug+ Ut = gg∙z+a∙x , a felszín
egyenlete így z =(-a/gg)∙x. Az (x,z) koordinátarendszer origójában x0=0 és z0=0 pontban
U0=0. A folyadékfelszín egyenlete a gyorsuló tartálykocsihoz rögzített (x,z) relatív
koordinátarendszerben, amely origója nyugalmi és gyorsuló rendszerben is azonos. A
gyorsuló folyadékfelszín egyben nyomás és potenciál szintvonal (3D –ben szintfelület) is,
így U0=UC, tehát 0= gg∙zC+a∙xC. Ismertek „C” pont koordinátái xC=5m és zC=-2m, illetve
gg=10N/kg, így a = -gg∙zC /xC=(-10)∙(-2)/5=4 m/s2.
B) Lásd ábra.
C) gg ismert; gt=-ai; ge merőleges a folyadékfelszínre, és ge -vel azonos irányba mutat a gradp.
D) Az origó és a „B” pont között hidrosztatika alapegyenlete:
p0+(gg∙z0+a∙x0)= pB+(gg∙zB+a∙xB)
Mivel x0=0 és z0=0, valamint x0 = xB , így a keresett nyomás fentit
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_005_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_005_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_005_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_005_img_04.png`

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_04gyak_2026o_peldak.md` – 7. oldal
PÉLDA (hidrosztatika: nehézségi és forgó erőtér együtt)
Az ábrán látható D=500mm átmérőjű,
H=600mm magas, függőleges tengelyű, a
p0 nyomásra felül közpen nyitott hengeres
tartály h=400mm magasságig vízzel van
töltve.
Az
ábra
az
=0
nyugalmi
folyadékfelszínt mutatja.
ADATOK:
g=10N/kg; víz=1000kg/m3; p0=105Pa
KÉRDÉSEK:
A)Mekkora állandó  szögsebességgel kell
megforgatni a hengert, hogy a víz éppen
elérje a tartály fedlapját?
B) Írja fel a forgó vízfelszín egyenletét
(alakja másodfokú forgásparaboloid,
lásd
ábra,
szaggatott
vonal!),
és
számítsa ki a tengelybeli lesüllyedést!
C)Hol található az a pont az A) kérdésben
kiszámolt  szögsebességgel forgó
folyadékban, ahol a legnagyobb a
túlnyomás? (Jelölje ezt a pontot az
ábrán „B”-vel!) Számítsa ki ebben a
pontban a túlnyomást! pB-p0=? [Pa]
D) Mekkora ekkor a tartály alján a
tengelyben (ábrán „C” pont) a nyomás
értéke? pC=? [Pa]

Felhasználandó: erőtér eredő potenciál két erőtér együttes fennállása esetén (nehézségi („g”), forgó („c”),
hidrosztatika alapegyenlete. Ábrázoló geometriából ismert, hogy egy egyenes hengerbe írható n=2. másodfokú
forgásparaboloid térfogata a henger térfogatának fele, ezért amennyit a nyugalomban lévő folyadékfelszíntől a
fedlapig felemelkedik a folyadék forgás közben (h*=H-h=600mm-400mm=200mm), ugyanannyit süllyed le a
tengelyben. A felszín egyenlete az eredő potenciálfüggvény alapján:
𝑈𝑒= 𝑈𝑔+ 𝑈𝑐
𝑈𝑒= 𝑔𝑔𝑧−𝑟2𝜔2
2

A forgásparaboloid alakú felszín tengelybeli talppontja legyen a (r,z) koordinátarendszer origója, azaz 𝑟0=0m,
𝑧0=0m pontban 𝑈𝑒,0 = 0.
0 = 𝑔𝑔𝑧−𝑟2𝜔2
2

A felszín egyenletét ebből kapjuk:
𝑧= 𝑟2𝜔2
2𝑔𝑔

A keresett szögsebességre rendezve:
𝜔= √2𝑔𝑔𝑧
𝑟2
és a forgó felszín fedlapot elérő sarokponti kooridináták (𝑟=R=D/2=0,25m; 𝑧=2h*=0,4m) behelyettesítése után
kapjuk a keresett szögsebesség érték
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_007_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_007_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_007_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_007_img_04.png`

---

## 6. tétel: Légköri nyomás magasság szerinti változása
- **Kötelező levezetés:** IGEN
- **Vizsgagyakoriság:** 4/31 vizsgasor, 13/25 fakZH
- **Hivatalos kérdés:** Vezesse le és ismertesse a légköri nyomás magasság szerinti változását kifejező összefüggést a) összenyomhatatlan közeg feltétel és b) izotermikus atmoszféra feltétel esetén! Rajzolja fel jellegre helyesen ezen feltételek esetén a nyomás magasság szerinti változását!

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E060) eloadas.md` – 27. oldal
A levegő sűrűség és a légköri nyomás a magasság függvényében
27
Dr. Suda Jenő Miklós
7.
=f(z)
sűrűség változása
a magasság függvényben
p=f(z)
nyomás változása
a magasság függvényben
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_027_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_026_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E060) eloadas.md` – 1. oldal
7.
Dr. Suda Jenő Miklós
1
4. Alkalmazások
4.1 Hidrosztatika, gyorsuló tartály
4.2 Kémény statikus huzata, függőleges gázvezeték, gyorsuló kocsi
       és forgó edény

4.3 Nyomásváltozás forgó edényben, a Venturi-cső
4.4 Kiömlés tartályból, izotermikus atmoszféra
4.5 Testek úszása, a mélyvízi hullám, radiális ventilátor, Euler-
        turbinaegyenlet
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E060) eloadas.md` – 19. oldal
7.
Dr. Suda Jenő Miklós
19
4.4 Izotermikus atmoszféra
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_019_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_019_img_02.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E060) eloadas.md` – 61. oldal
Összefoglalás
-
Hidrosztatika alapegyenlete
-
Erőtér és folyadékfelszín kapcsolata
-
Példák: gg, gt, gc (gyorsuló kocsi, forgó tartály)
-
Izotermikus atmoszféra (áll.)
-
Bernoulli-egyenlet stacioner és instacioner
áramlásokra (Venturi-mérő, kiáramlás tartályból)
-
Áramlástechnikai gépek
-
Axiális és radiális ventilátorok, jelleggörbe
-
Euler-turbinaegyenlet
Dr. Suda Jenő Miklós
61
7.
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E060_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 4. oldal
5

Feladatok
124

3.4. lecke
Az Euler-egyenlet természetes koordináta-rendszerben   M: 1F + 5V
3.4.1.pont
A természetes koordinátarendszerben felírt komponensegyenletek
125
K.3.4.1., K.3.4.2., K.3.4.3., K.3.4.4., K.3.4.5.,
K.3.4.6., T.3.4.1., P.3.4.1.
B5, B3, F, É, J,
3.4.2. pont
Alkalmazások
129
T.3.4.2., KZ.3.2.
B5, B3, F,

Feladatok
132

Fejezetzáró feladatok
133

Megoldások
135

4. Fejezet
Alkalmazások
139

4.1. lecke
Hidrosztatika, gyorsuló tartály   M: 3F
4.1.1.pont
A hidrosztatika alapegyenlete
142
K.4.1.1., K.4.1.2., T.4.1.1., T.4.1.2., T.4.1.4.,
KZ.4.1., TZ.4.5., P.4.1.1.
B5, B3, F,
4.1.2. pont
Nyomás változása tartályban
143
K.4.1.3., K.4.1.4., T.4.1.3., P.4.1.2., P.4.1.3.
B5, B3, F,
4.1.3. pont
Az erőtér és a folyadékfelszín helyzete
145
K.4.1.5., KZ.4.2.
B5, B3*, F,

Feladatok
146
* csak az elv és a következtetések

4.2. lecke
Kémény statikus huzata, függőleges gázvezeték, gyorsuló kocsi és forgó edény   M: 13F
4.2.1.pont
A statikus huzat számítása
148
T.4.2.3., KZ.4.4., P.4.2.3., P.4.2.5.
B5, B3, F,
4.2.2. pont
Függőleges gázvezeték
150
T.4.2.2.
B5, B3, F
4.2.3. pont
Gyorsuló kocsi, forgó edény
151
K.4.2.1., K.4.2.2., T.4.2.1., T.4.2.4., KZ.4.3.,
P.4.2.1., P.4.2.2., P.4.2.7. - 13.
B5, F,

Feladatok
155

4.3. lecke
Nyomásváltozás forgó edényben, a Venturi-cső   M: 10F
4.3.1.pont
A nyomás változása forgó edényben
157
K.4.3.1., T.4.3.1., T.4.3.2., TZ.4.1., TZ.4.2.,
TZ.4.3., P.4.3.2. - 5., P.4.3.7.
B5, F,
4.3.2. pont
Térfogatárammérés Venturi-csővel
160
K.4.3.2., K.4.3.3., P.4.3.1., P.4.3.6., P.4.3.8. -
10.
B5, F,

Feladatok
163

4.4. lecke
Kiömlés tartályból, izotermikus atmoszféra   M: 18F
4.4.1.pont
Kiömlés tartályból
166
K.4.4.1., K.4.4.3., T.4.4.2., KZ.4.5., P.4.4.2.-
15., P.4.4.18
B5, F,
4.4.2. pont
Az izotermikus atmoszféra
171
K.4.4.2., T.4.4.1., TZ.4.4

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_08gyak_2026o_peldak.md` – 1. oldal
8.GYAKORLAT (8. oktatási hét) ÁRAMLÁSTAN BSc
Témakörök:
• Hidrosztatika ≠állandó közegre: izotermikus atmoszféra. (g=9,81 N/kg értékkel számoljon!)
• Az előző 1.-7. heti bármely anyagrészből gyakorlás a 2026.10.30. péntek 14:15h (K150) fakultatív ZH-ra.

PÉLDA (izoterm atmoszféra) g=9,81N/kg
A z0 =0m tengerszinten a nyomás legyen p0=1,0135·105Pa, a hőmérséklet pedig T0=288K=állandó.
/ Levegőre: R=287 J/(kgK), g=9,81 N/kg /
KÉRDÉSEK:
A) Határozza meg, hogy a tengerszint felett milyen 𝐻∗ magasságban csökkenne le a p nyomás
zérusra, ha az egész légkörben állandónak tételeznénk fel a levegő sűrűségét!
MEGOLDÁS: 0=áll. feltételt használva bármely zi magasságon a pi nyomás a 0=áll. feltétellel
levezetett p=f(z) kifejezést használva felírható:
𝑝𝑖= 𝑝0 −𝜌0 ∙𝑔∙(𝑧𝑖−𝑧0) = 𝑝0 −𝜌0 ∙𝑔∙𝑧𝑖
Keressük azt a z=H*=? magasságot, amikor p=0Pa. A sűrűség 0 ≈1,226kg/m3, ezzel
0 = 101325𝑃𝑎−1,226 ∙9,81 ∙𝐻∗
tehát
𝐻∗=
𝑝0
𝜌0 ∙𝑔=
𝑝0
𝑝0
𝑅𝑇0
∙𝑔
= 𝑅𝑇0
𝑔= 287 ∙288
9,81
= 8426𝑚
B) Mekkora viszont a p nyomás a légkör a) kérdésben kiszámolt 𝐻∗ magasságában az ún. izotermikus
atmoszféra feltételezéssel?
MEGOLDÁS: Izoterm atmoszféra feltételt használva bármely zi magasságon a pi nyomás az izoterm
atmoszféra feltétellel levezetett p=f(z) kifejezéssel számítható:
𝑝𝑖= 𝑝0 ∙𝑒
− 𝑔∙(𝑧𝑖−𝑧0)
𝑅∙𝑇0

A zi =𝐻∗= 8426m ismeretében a külső nyomás  pkülső    kiszámítható: pkülső=p0∙0,36788=37275 Pa
Ha p0 szorzóját paraméteresen felírjuk, akkor az egyszerűsödik e-1 alakúra:
𝑝𝑖= 𝑝0 ∙𝑒
− 𝑔∙(𝐻∗)
𝑅∙𝑇0 = 𝑝0 ∙𝑒
−
𝑔∙( 𝑝0
𝜌0∙𝑔)
𝑅∙𝑇0
= 𝑝0 ∙𝑒− 1 = 37275𝑃𝑎

C) Ábrázolja diagramon a p=f(z)
nyomás magasság szerinti változását
az A) és B) kérdésben érvényes
feltételek szerint és rajzolja be az A)
és B) kérdésben kiszámolt (p;z)
koordinátájú pontokat!
„A” pont (p=0Pa; z=8426m)
„B” pont
(p=37275Pa;z=8426m)

z  [km]
p [Pa]
z0=0
p=0Pa
5km
10
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_001_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_001_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_001_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_001_img_04.png`

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_08gyak_2026o_peldak.md` – 6. oldal
PÉLDA (izoterm atmoszféra) g=9,81N/kg
Öt barátja elutazott ötfelé (lásd alábbi helyek). Ön nem
tudja, ki hova utazott, csak az öt helyet adták meg. Azt
tudja, hogy mind az öten a hotelekben pont egy-egy 10.
emeleti szobát vesznek ki. A hotelek földszintjének
z0=0m tengerszint feletti zi[m] magasságai ismertek:

     zi
Nepál
Hotel Kathmandu
  1298 m
Zimbabwe
Hotel Harare

  1480 m
USA

Hotel Denver
  1625 m
Svájc

Hotel Alpine

  1700 m
Mexikó
Hotel Tequila
  2216 m
Tudjuk, hogy a hotelek emeletei mindenhol 3m magasak.
A legjobb barátja a mellékelt képet, a saját 10. emeleti
hotelszoba ablakából készített fotót küldi Önnek a mai fak-zh-ra bíztatásul. Tudja, hogy az okostelefonjára
mindenkinek fel van telepítve az
 „izoterm atmoszféra” nevű ingyenes app, amely a GPS és I.S.A. adatok
alapján a helyi p[Pa] légnyomást kiszámítja és öt tizedesjegy-pontossággal ráteszi a fotó bal alsó sarkára.
ADATOK: Az I.S.A. (Int.Stand.Atm.) adatok: p0 = 101325 Pa;  T0 = 288 K;  R = 287 J/(kgK);  g = 9,81 N/kg
KÉRDÉS: A fotó ismeretében, izoterm atmoszférát feltételezve számítással indokolja, hova utazott a legjobb
barátja!
MEGOLDÁS (A lap túloldalán is folytathatja a megoldást)

Izotermikus atmoszféra feltétel esetén a p=f(z) függvény ismert:
𝑝(𝑧) = 𝑝0 ∙𝑒
−𝑔(𝑧−𝑧0)
𝑅𝑇0

A fénykép alapján ismert a p(z)=83240,33436 Pa nyomás értéke, ehhez keressük a z magasságot.

Fenti alakot rendezve z-re kapjuk:
ln 𝑝
𝑝0
= −𝑔(𝑧−𝑧0)
𝑅𝑇0

azaz:
𝑧= −𝑅𝑇0
𝑔∙ln 𝑝
𝑝0

behelyettesítve:
𝑧= −287 ∙288
9,81
∙ln 83240,33436
101325
= 1656,5𝑚

Tehát a fotó z = 1656,5 m tengerszint-feletti magasságban készült valamelyik hotelben.

Bármelyik hotel 10. emeletén állva és a fényképezőgépet kb. 1,5m magasságban tartva a fotókészítés
tengerszint-feletti magassága z = zi+10∙3m + 1,5m = zi + 31,5 m.

Ebből zi = z - 31,5m, vagyis 
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_006_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_006_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_006_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_08gyak_2026o_peldak/page_006_img_04.png`

---

## 7. tétel: Bernoulli-egyenlet (stacioner és instacioner)
- **Kötelező levezetés:** IGEN
- **Vizsgagyakoriság:** 27/31 vizsgasor, 25/25 fakZH
- **Hivatalos kérdés:** Az Euler-egyenletből kiindulva vezesse le a Bernoulli-egyenlet általános alakját! Fizikai alapelv és érvényességi feltételek ismertetése. Elemezze az egyes tagok jelentését, és mutassa meg elhagyásuk, átalakításuk feltételeit és egyszerűsített alakjait! Stacioner és instacioner áramlásokra felírt alak értelmezése.

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E051) eloadas.md` – 10. oldal
4.
Dr. Suda Jenő Miklós
10
Összefoglalás
3.1 A folyadékrészek gyorsulása
3.2 Az Euler-egyenlet
▪
Folyadékrészek mozgása
▪
Teljes gyorsulás, lokális és konvektív gyorsulás
▪
Elemi folyadékrészre ható erők felírása
▪
Newton II. törvénye alapján mozgásegyenlet
▪
Euler-egyenlet különböző alakjai
Következő témakör:
3.3 A Bernoulli-egyenlet, a statikus nyomás, a dinamikus nyomás és az össznyomás
3.4 Az Euler-egyenlet természetes koordináta-rendszerben
A tankönyv 3. fejezetének további részében az Euler-egyenlet vonalintegrálját, az ún. Bernoulli-
egyenletet írjuk fel. Továbbá, megismerjük az össznyomás, statikus nyomás és dinamikus nyomás
fogalmakat, illetve felírjuk az Euler-egyenletet egy speciális ún. természetes koordináta-rendszerben,
mely egy, a mérnöki gyakorlatban (pl. járműáramlástanban is) igen jól használható kifejezéshez vezet.
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E051_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E052) eloadas.md` – 1. oldal
6.
Dr. Suda Jenő Miklós
1
3. Az Euler-egyenlet és
    a Bernoulli-egyenlet
3.1 A folyadékrészek gyorsulása
3.2 Az Euler-egyenlet

3.3 A Bernoulli-egyenlet, a statikus nyomás, a dinamikus nyomás
      és az össznyomás
3.4 Az Euler-egyenlet természetes koordináta-rendszerben
EULER, Leonhard (1707-1783)
BERNOULLI, Daniel (1700-1782)
PRANDTL, Ludwig (1875-1953)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E052_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E052) eloadas.md` – 63. oldal
6.
Dr. Suda Jenő Miklós
63
Összefoglalás
-
Levezettük a Bernoulli-egyenletet az Euler-egyenlet
vonalintegráljaként
-
Bevezettük az össznyomás, a dinamikus nyomás a statikus nyomás
fogalmát (Prandtl nyomán)
-
Felírtuk az Euler-egyenletet áramvonal adott pontjához rögzített ún.
természetes koordináta-rendszerben
-
Bemutattuk fenti egyenlet normális irányú komponens-egyenletének
két fő alkalmazását (görbült áramvonalak alapján test körüli
nyomáseloszlás elemzése, illetve könyökidomban nyomáskülönbség
mérésével térfogatáram becslése)
Következő témakör:
A tankönyv 4. fejezetében az eddigi ismeretek alkalmazásairól lesz szó.
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E052_eloadas/page_001_img_01.png`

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

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 3. oldal
4
2.1.2. pont
Stacionárius és instacionárius áramlások
60
K.2.1.1., T.2.1.1., T.2.1.2.T.2.1.3., TZ.2.3.,
TZ.2.5., TZ.2.7.
B5, B3, F, É, J,
2.1.3. pont
Az áramlások szemléltetése
63
K.2.1.2.
B5, B3, F, É, J,

Feladatok
69

2.2. lecke
A potenciálos örvény   M: 3F + 2V
2.2.1.pont
Az örvény áramképe
71
KZ.2.5., P.2.2.2.
B5, B3* F
2.2.2.pont
A sebességtér rotációja
72
KZ.2.1., P.2.2.3.
B5, B3, F
2.2.3.pont
A potenciálos örvény sebességtere
74
K.2.2.1., T.2.2.1., P.2.2.1.
B5, F
2.2.4.pont
A sebességi potenciál
75
T.2.2.2., KZ.2.2.
B5, F,

Feladatok
76
* csak a síkáramlás definíciója
2.3. lecke
A kis folyadékrész mozgása, a Laplace differenciálegyenlet   M: 1V
2.3.1.pont
A deriválttenzor felbontása
78
K.2.3.2., TZ.2.1.
B5, F, M,
2.3.2.pont
A folyadékhasáb mozgása, deformációja
79
K.2.3.1.
B5, F, M,
2.3.3.pont
A Laplace-differenciálegyenlet
80
K.2.3.3.
B5, F,

Feladatok
81

2.4. lecke
A folytonosság (kontinuitás) tétele   M: 5F
2.4.1.pont
A folytonosság tétele
82
K.2.4.2., K.2.4.4., T.2.4.1., T.2.4.2., KZ.2.4.,
KZ.2.6., T.Z.2.2., TZ.2.4., TZ.2.8.
B5, B3*, F
2.4.2.pont
A folytonosság tételének alkalmazása áramcsőre
84
T.2.4.3., KZ.2.3., TZ.2.6., P.2.4.2., P.2.4.4.
B5, B3, F, É, J,
2.4.3.pont
Átlagsebesség és térfogatáram számítás csőben
85
K.2.4.1., P.2.4.3., P.2.4.5.
B5, B3, F,
2.4.4.pont
Jellemzők lokális és konvektív megváltozása
86
K.2.4.3.
B5, B3**,F,
2.4.5.pont
Az áramfüggvény
88
T.2.4.3., T.2.4.4., KZ.2.2.
M

Feladatok
91
  * csak a levezetés végeredménye, ** csak az alapgondolatok

Fejezetzáró feladatok
93

Megoldások
96

3. Fejezet
Az Euler-egyenlet és a Bernoulli-egyenlet
99

3.1. lecke
A folyadékrészek gyorsulása   M: 2F + 1V
3.1.1.pont
A folyadékrész lokális és konvektív gyorsulása
101
K.3.1.1., K.3.1.3., T.3.1.1., P.3.1.1.
B5, B3*, F,  É*, J*,
3.1.2. pont
A konvektí

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 4. oldal
5

Feladatok
124

3.4. lecke
Az Euler-egyenlet természetes koordináta-rendszerben   M: 1F + 5V
3.4.1.pont
A természetes koordinátarendszerben felírt komponensegyenletek
125
K.3.4.1., K.3.4.2., K.3.4.3., K.3.4.4., K.3.4.5.,
K.3.4.6., T.3.4.1., P.3.4.1.
B5, B3, F, É, J,
3.4.2. pont
Alkalmazások
129
T.3.4.2., KZ.3.2.
B5, B3, F,

Feladatok
132

Fejezetzáró feladatok
133

Megoldások
135

4. Fejezet
Alkalmazások
139

4.1. lecke
Hidrosztatika, gyorsuló tartály   M: 3F
4.1.1.pont
A hidrosztatika alapegyenlete
142
K.4.1.1., K.4.1.2., T.4.1.1., T.4.1.2., T.4.1.4.,
KZ.4.1., TZ.4.5., P.4.1.1.
B5, B3, F,
4.1.2. pont
Nyomás változása tartályban
143
K.4.1.3., K.4.1.4., T.4.1.3., P.4.1.2., P.4.1.3.
B5, B3, F,
4.1.3. pont
Az erőtér és a folyadékfelszín helyzete
145
K.4.1.5., KZ.4.2.
B5, B3*, F,

Feladatok
146
* csak az elv és a következtetések

4.2. lecke
Kémény statikus huzata, függőleges gázvezeték, gyorsuló kocsi és forgó edény   M: 13F
4.2.1.pont
A statikus huzat számítása
148
T.4.2.3., KZ.4.4., P.4.2.3., P.4.2.5.
B5, B3, F,
4.2.2. pont
Függőleges gázvezeték
150
T.4.2.2.
B5, B3, F
4.2.3. pont
Gyorsuló kocsi, forgó edény
151
K.4.2.1., K.4.2.2., T.4.2.1., T.4.2.4., KZ.4.3.,
P.4.2.1., P.4.2.2., P.4.2.7. - 13.
B5, F,

Feladatok
155

4.3. lecke
Nyomásváltozás forgó edényben, a Venturi-cső   M: 10F
4.3.1.pont
A nyomás változása forgó edényben
157
K.4.3.1., T.4.3.1., T.4.3.2., TZ.4.1., TZ.4.2.,
TZ.4.3., P.4.3.2. - 5., P.4.3.7.
B5, F,
4.3.2. pont
Térfogatárammérés Venturi-csővel
160
K.4.3.2., K.4.3.3., P.4.3.1., P.4.3.6., P.4.3.8. -
10.
B5, F,

Feladatok
163

4.4. lecke
Kiömlés tartályból, izotermikus atmoszféra   M: 18F
4.4.1.pont
Kiömlés tartályból
166
K.4.4.1., K.4.4.3., T.4.4.2., KZ.4.5., P.4.4.2.-
15., P.4.4.18
B5, F,
4.4.2. pont
Az izotermikus atmoszféra
171
K.4.4.2., T.4.4.1., TZ.4.4

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_05gyak_2026o_peldak.md` – 1. oldal
5.GYAKORLAT (5. oktatási hét) ÁRAMLÁSTAN BSc
5. heti előadáson elhangzott: konvektív gyorsulás átalakítása, Euler-egyenlet, Bernoulli-egyenlet (még nem:
Euler-egyenlet alakja természetes koordinátarendszerben, izoterm atmoszféra, Bernoulli-egyenlet alkalmazása
instacioner áramlásra még nem, csak stacionerre.)
Témakörök az 5. heti 5. gyakorlatra:
- Bernoulli-egyenlet (ideális közeg (=áll., =0)), stacioner áramlás, potenciálos erőtér, ❶->❷ áramvonal)
PÉLDA (Bernoulli-egyenlet, ideális közeg stacioner áramlása,
folytonosság tétele)
Az ábrán látható csővégi íves könyökidom
A1=500cm2
keresztmetszetében
ismert
a
statikus nyomás p1,stat=250000Pa értéke. Az
szűkülő
idom
A2=250cm2
kilépő
keresztmetszete a p0=105Pa külső nyomásra
nyitott. Az idomból víz (víz=1000kg/m3)
áramlik
állandó
v2
átlagsebességgel
a
szabadba. Az „1” és „2” csőtengelyek által
bezárt szög (=30°) az ábrán látható.
FELTÉTELEK: stacioner állapot; ideális közeg az
idom tengelye a vízszintes síkban fekszik: a
nehézségi
erőtér
hatása
elhanyagolható.
KÉRDÉSEK: Határozza meg az „1” és „2”
keresztmetszetekben az átlagsebességek, a
dinamikus nyomások és az össznyomások, valamint a kilépő keresztmetszetbeli statikus
nyomás értékét!
MEGOLDÁS (a lap túloldalán is folytathatja)
A Bernoulli-egyenlet alakja „1” és „2” pontok között (=0, stacioner eset, =állandó, potenciálos
erőtér, 1→2 pontok közötti áramvonalon integrálunk):
𝑝1 + 𝜌
2 ∙v1
2 + 𝜌∙𝑔∙𝑧1 = 𝑝2 + 𝜌
2 ∙v2
2 + 𝜌∙𝑔∙𝑧2
Rendezve kapjuk (p2,stat= p0=100000Pa ismert, z1=z2 ismert):
𝜌
2 ∙(v2
2 −v1
2) = 𝑝1 −𝑝0
Folytonosság tétele 1→2 pontok közötti áramcsőre (qV=v∙A=állandó, mivel ideális közegre =áll.):
v1𝐴1 = v2𝐴2
A Bernoulli-egyenlet pl. v2 kiemelésével, majd folytonosság tétel felhasználásával kapjuk:
𝜌
2 ∙v2
2 (1 −
v12
v2
2) = 𝑝1 −𝑝0    azaz
𝜌
2 ∙v2
2 (1 −(
𝐴2
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_001_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_001_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_001_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_001_img_04.png`

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_05gyak_2026o_peldak.md` – 6. oldal
PÉLDA (Bernoulli-egyenlet alkalmazása stacioner áramlásra)
Egy felül zárt, a folyadékfelszín
feletti
légtérben
pt=5bar
nyomású, H=5m szintig vízzel
töltött
tartályhoz
alul
két
különböző
átmérőjű
és
hosszúságú, vízszintes tengelyű
csőszakasz
csatlakozik.
A
csővégen lévő gömbcsap teljesen
nyitott a p0 nyomású szabadra.
FELTÉTELEK: stacioner áramlási
állapot, =0, =áll., Atartály>>Acső,
azaz a tartályban a folyadékfelszín lesüllyedése elhanyagolható. Az átmeneti idomok és a
gömbcsap hosszúsága elhanyagolható. A nyitott gömbcsap be- és kiáramlási keresztmetszete
azonos a csatlakozó csőével.
ADATOK: p0=105Pa; =1000kg/m3; d1=200mm; d2=100mm; g=10N/kg; L1=20m; L2=20m;
lA=15m
KÉRDÉSEK:
A) Számítsa ki az „A” pontbeli áramlási sebességet!
B) Számítsa ki az „A” pontbeli statikus nyomás és dinamikus nyomás értékét!
+ KÉRDÉS: Az „A” pont statikus nyomása megnő vagy lecsökken, ha a második (L2) csővezetékszakaszt
függőlegesen lefelé fordítva szereljük fel? (minden egyéb adat azonos) Válaszát számítással indokolja!
MEGOLDÁS (A lap túloldalán is folytathatja a megoldást)
A)A tartály folyadékfelszín egy pontja („1”) és a kiáramlási keresztmetszetben felvett („2”) pont közötti
áramvonalon felírva a Bernoulli-egyenlet megadott feltételeknek megfelelő alakját:
𝑝1 + 𝜌
2 v1
2 + 𝜌𝑔𝑧1 = 𝑝2 + 𝜌
2 v2
2 + 𝜌𝑔𝑧2
Kapjuk a kiáramlási sebességre
v2 = √2(𝑝𝑡−𝑝0)
𝜌
+ 2𝑔𝐻= √2(500000 −100000)
1000
+ 2 ∙10 ∙5 = √800 + 100 = 30𝑚/𝑠
A folytonosság tételét a kilépési „2” és az „A” pont között felírva kapjuk az „A” pontbeli áramlási
sebességet:
v𝐴= v2
𝐴2
𝐴𝐴
= v2 (𝑑2
𝑑1
)
2
= 30 ∙1
4 = 7,5𝑚/𝑠
B) Az „A” pontbeli statikus nyomás pl. az „A” pont és a „2” pont közötti áramvonalra felírt Bernoulli-
egyenletből kapható:
𝑝𝐴+ 𝜌
2 v𝐴
2 + 𝜌𝑔𝑧𝐴= 𝑝2 + 𝜌
2 v2
2 + 𝜌𝑔𝑧2
Fentit zA=z2 felhasználásával az „A” pontbeli keresett p
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_006_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_006_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_006_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_05gyak_2026o_peldak/page_006_img_04.png`

---

## 8. tétel: Örvénytételek (Thomson/Kelvin, Helmholtz I. és II.)
- **Kötelező levezetés:** nem
- **Vizsgagyakoriság:** 0/31 vizsgasor, 8/25 fakZH
- **Hivatalos kérdés:** Írja fel és ismertesse az örvénytételek (Thomson (Lord Kelvin) tétel, Helmholtz I. és Helmholtz II. tételek) fizikai jelentését és adja meg milyen feltételek esetén érvényesek! Magyarázatát illusztrálja vázlatrajzzal!

### Releváns kivonatok
#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E070) eloadas.md` – 29. oldal
5. Örvénytételek (összefoglalás)
Thomson-tétel és a Helmholtz I. és II. tételek áttekintése:
-
a cirkuláció időbeni megváltozása zérus ( d/dt = 0 )
-
súrlódásmentes közegben örvényesség megmaradása (örvényesség
nem keletkezhet és nem tűnhet el)
-
indulási és megállási örvény
-
örvényvonal / örvényfelület / örvénycső
-
egy folyékony örvényvonal mindig ugyanazon folyadékrészekből áll
-
egy folyékony örvénycső hossza mentén bármely metszetében a
cirkuláció állandó
-
örvénycső nem fejeződhet be az áramlási térben, az
-
vagy zárt gyűrűt alkot
-
vagy az áramlási tér határáig ér.
Dr. Suda Jenő Miklós
29
8.
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E070) eloadas.md` – 8. oldal
8.
Dr. Suda Jenő Miklós
8
5. Örvénytételek
5.1.    A Thomson-tétel és alkalmazása
5.1.1. A Thomson-tétel levezetése
5.1.2. Az indulási és a megállási örvény
5.2.     Helmholtz I. és II. tétele
5.2.1.  Helmholtz I. tétele
5.2.2.  Helmholtz II. tétele
5.2.3.  Alkalmazások
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_001_img_01.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E070) eloadas.md` – 2. oldal
8.
Dr. Suda Jenő Miklós
2
Örvénytételek
örvénycső megnyúlása
örvényágyú
Szárnyvégi indukált örvények
örvénygyűrű (vortex ring)
örvénycső (vortex tube)
indukált örvények (induced vortices)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E070) eloadas.md` – 28. oldal
8.
Dr. Suda Jenő Miklós
28
Örvénytételek
Indukált örvények
örvénycső megnyúlása
örvényágyú
örvénygyűrű  (vortex ring)
örvénycső (vortex tube)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_02.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_03.png`

#### Forrás: `02_Elmelet/Eloadasok/BMEGEATARAM (S2026E070) eloadas.md` – 35. oldal
8.
Dr. Suda Jenő Miklós
35
Örvénytételek
… örvénycső nem fejeződhet be az
áramlási térben: vagy az áramlási tér
határáig ér (örvénycső megnyúlása)
Képek: `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_001_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_01.png`, `public/figures/02_Elmelet_Eloadasok_BMEGEATARAM_S2026E070_eloadas/page_002_img_03.png`

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 5. oldal
6

5. Fejezet
Örvénytételek
193

5.1. lecke
A Thomson tétel és alkalmazása   M: 12V
5.1.1.pont
A Thomson-tétel levezetése
195
T.5.1.1., T.5.1.2., TZ.5.1., TZ.5.2.
B5, B3*, F,
5.1.2. pont
Indulási és megállási örvény
197

B5, B3*, F, M
5.1.3. pont
Sebességmegoszlás egyenletesítése
201
K.5.1.1., K.5.1.2.
B5, B3*, F, M
5.1.4. pont
Áramlás víztározó medencében
205

M
5.1.5.pont
Örvényes áramlások leírása áramfüggvény segítségével
208

M

Feladatok
210
* csak a feltételek és a levezetés eredménye
5.2. lecke
Helmholtz I. és II. tétele és alkalmazásuk   M: 8V
5.2.1.pont
Helmholtz I. tétele
211
T.5.2.1.
B5, B3*, F,
5.2.2. pont
Helmholtz II. tétele
212
K.5.2.2.
B5, B3*, F,
5.2.3. pont
Alkalmazások
213
K.5.2.1., KZ.5.1., KZ.5.2.
B5, B3*, F,

Feladatok
218
* csak a végeredmény és a feltételek értelmezése

Fejezet záró feladatok
219

Megoldások
220

6. Fejezet
Áramlástani mérések
221

6.1. lecke
A felületi feszültség   M: 1F
6.1.1.pont
A felületi feszültség jellemzése
223
T.6.1.1.
B5,
6.1.2. pont
A felületi feszültség által okozott túlnyomás
224
K.6.1.2., T.6.1.2, TZ.6.1., P.6.1.1.
B5,
6.1.3. pont
A folyadékcseppek alakja
225

B5, F,
6.1.4.pont
Kapilláris felemelkedés
226
K.6.1.1., T.6.1.3., KZ.6.2. TZ.6.3.
B5, B3*,

Feladatok
227
* csak a jelenség ismerete
6.2. lecke
A nyomás mérése   M: 3F + 5V
6.2.1.pont
Az U-csöves manométer
229
K.6.2.1., P.6.2.2.
B5, B3, F,
6.2.2. pont
A fordított U-csöves manométer
231

B5, B3, F,
6.2.3. pont
A relatív hiba csökkentésének lehetőségei
231
K.6.2.2., K.6.2.3., K.6.2.4., T.6.2.1., KZ.6.1.,
P.6.2.1., P.6.2.3.
B5, B3, F,
6.2.4.pont
Rugalmas test deformációján alapuló műszerek
234

B5, B3, F, É, J,
6.2.5.pont
Gyakorlati nyomásmérési problémák
235

B5, B3, F, É, J,

Feladatok
238

6.3. lecke
A sebesség és a térfogatáram mérése   M: 9F + 7V
6.3.1.pont

#### Forrás: `02_Elmelet/Jegyzet_es_segedanyag/LajosT-Az-aramlastan-alapjai-hasznalata2015_2026.md` – 3. oldal
4
2.1.2. pont
Stacionárius és instacionárius áramlások
60
K.2.1.1., T.2.1.1., T.2.1.2.T.2.1.3., TZ.2.3.,
TZ.2.5., TZ.2.7.
B5, B3, F, É, J,
2.1.3. pont
Az áramlások szemléltetése
63
K.2.1.2.
B5, B3, F, É, J,

Feladatok
69

2.2. lecke
A potenciálos örvény   M: 3F + 2V
2.2.1.pont
Az örvény áramképe
71
KZ.2.5., P.2.2.2.
B5, B3* F
2.2.2.pont
A sebességtér rotációja
72
KZ.2.1., P.2.2.3.
B5, B3, F
2.2.3.pont
A potenciálos örvény sebességtere
74
K.2.2.1., T.2.2.1., P.2.2.1.
B5, F
2.2.4.pont
A sebességi potenciál
75
T.2.2.2., KZ.2.2.
B5, F,

Feladatok
76
* csak a síkáramlás definíciója
2.3. lecke
A kis folyadékrész mozgása, a Laplace differenciálegyenlet   M: 1V
2.3.1.pont
A deriválttenzor felbontása
78
K.2.3.2., TZ.2.1.
B5, F, M,
2.3.2.pont
A folyadékhasáb mozgása, deformációja
79
K.2.3.1.
B5, F, M,
2.3.3.pont
A Laplace-differenciálegyenlet
80
K.2.3.3.
B5, F,

Feladatok
81

2.4. lecke
A folytonosság (kontinuitás) tétele   M: 5F
2.4.1.pont
A folytonosság tétele
82
K.2.4.2., K.2.4.4., T.2.4.1., T.2.4.2., KZ.2.4.,
KZ.2.6., T.Z.2.2., TZ.2.4., TZ.2.8.
B5, B3*, F
2.4.2.pont
A folytonosság tételének alkalmazása áramcsőre
84
T.2.4.3., KZ.2.3., TZ.2.6., P.2.4.2., P.2.4.4.
B5, B3, F, É, J,
2.4.3.pont
Átlagsebesség és térfogatáram számítás csőben
85
K.2.4.1., P.2.4.3., P.2.4.5.
B5, B3, F,
2.4.4.pont
Jellemzők lokális és konvektív megváltozása
86
K.2.4.3.
B5, B3**,F,
2.4.5.pont
Az áramfüggvény
88
T.2.4.3., T.2.4.4., KZ.2.2.
M

Feladatok
91
  * csak a levezetés végeredménye, ** csak az alapgondolatok

Fejezetzáró feladatok
93

Megoldások
96

3. Fejezet
Az Euler-egyenlet és a Bernoulli-egyenlet
99

3.1. lecke
A folyadékrészek gyorsulása   M: 2F + 1V
3.1.1.pont
A folyadékrész lokális és konvektív gyorsulása
101
K.3.1.1., K.3.1.3., T.3.1.1., P.3.1.1.
B5, B3*, F,  É*, J*,
3.1.2. pont
A konvektí

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_02gyak_2026o_peldak.md` – 6. oldal
PÉLDA (Newton-féle viszkozitási törvény)
Egy áruház pneumatikus csőpostájának vizsgált szakasza egy vízszintes, ØD=100mm belső átmérőjű
egyenes, L=100m hosszú cső, melyben vaxiális=20m/s állandó sebességgel mozog a (Ød=99,5mm,
l=200mm) henger alakú tok. A csőben lévő levegő sűrűsége 1,25kg/m3, viszkozitása 1,610-5 m2/s,
R=287J/kg/K. Feltételek: stacioner állapot, =áll., lineáris sebességprofil az l hosszú résben, ahol a
Newton-féle viszkozitási törvény használható.
KÉRDÉS: Mekkora P[W] teljesítmény szükséges a légrésveszteség legyőzéséhez?

MEGOLDÁS
Sebesség:

vaxiális=20 m/s
Csúsztatófeszültség:

𝜏= 𝜇
𝜕𝛾
𝜕𝑡≅𝜇
𝜕v𝑎𝑥𝑖á𝑙𝑖𝑠
𝜕𝑟
,
ahol ∂vaxiális =vaxiális – 0 = 20 m/s, és ∂r=h=(D-d)/2= 0,25mm=2,5·10-4m. Mivel a kinematikai viszkozitás
adott, a sűrűség ismeretében a dinamikai viszkozitás számítható:  =·=1,25·1,6·10-5 kg/(m·s), azaz
=2·10-5 kg/(m·s), ezekkel:

=1,6 Pa
Axiális erő:

Faxiális=·Apalást= 0,100279637 N   (≈0,1003 N)
ahol a nyírt folyadékfelszín a résben egy közép hengerpalást felület:
Apalást=dközép··l=0,09975m··0,2m=6,2674773·10-2 m2
A nyírt folyadék (rés) középátmérője:

dközép=d+h= 99,5mm+0,25mm=99,75mm
A résben nyírt folyadékra a veszteségteljesítmény: Pveszt=Faxiális·vaxiális= 2,00559275  W  (≈2 W)

PÉLDA (Newton-féle viszkozitási törvény) Otthoni gyakorláshoz
Egy L=100m hosszú pneumatikus csőposta egy szakasza látható az alábbi ábrán. A cső tengelye
vízszintes, a belső átmérője ØD=78mm. A csövet levegő tölti ki. A csőben vaxiális=20m/s állandó
sebességgel mozog a henger alakú, Ød=77,5mm átmérőjű és l=135mm hosszú tok. FELTÉTELEK:
Stacioner állapot. A sűrűség és a viszkozitás állandó. A mozgó tok és az álló csőfal közötti l hosszú
vékony résben a résméret a kerület mentén mindenhol állandónak tekinthető. Az l hosszú vékony
résben sugárirányban lineári
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_02gyak_2026o_peldak/page_004_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_02gyak_2026o_peldak/page_006_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_02gyak_2026o_peldak/page_006_img_02.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_02gyak_2026o_peldak/page_006_img_03.png`

#### Forrás: `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_04gyak_2026o_peldak.md` – 11. oldal
PÉLDA (hidrosztatika: csak forgó erőtér, izoterm de lev≠áll.)
Gázcentrifuga: Az ábrán látható centrifugában
levegőt forgatunk. A tengelynél nyitott a sugárirányú
cső, a RB sugáron lévő végénél zárt. A külső és a belső
levegő
„érintkezik”,
hőmérsékletét
tekintsük
állandónak (izoterm). A külső nyomás p0, és a külső
levegő sűrűség lev,0 ismert.
ADATOK:
Rlev=287 J∙kg-1∙K-1 ;
lev,0=1,2kg/m3
p0=105Pa

RB=0,2m
KÉRDÉS: Mekkora állandó  szögsebességgel kell megforgatni a csövet a tengely körül, hogy
a „B” pontban 2 bar nyomás alakuljon ki?
MEGOLDÁS
A gáztörvényből
𝜌𝑙𝑒𝑣,0 =
𝑝0
𝑅𝑙𝑒𝑣∙𝑇0

a hőmérséklet kiszámítható:
𝑇0 =
𝑝0
𝑅𝑙𝑒𝑣∙𝜌𝑙𝑒𝑣,0
= 100000
287 ∙1,2 = 290,36𝐾
Csak a forgó (centrifugális) erőtér hatására jön létre sugárirányban nyomásváltozás.
𝑔𝑐= 𝑟∙𝜔2
𝑈𝑐= −𝑟2 ∙𝜔2
2
+ 𝑘𝑜𝑛𝑠𝑡.

Így a 𝑔𝑐= −grad𝑈𝑐   és  grad𝑝= 𝜌𝑙𝑒𝑣∙𝑔   alapján kapjuk a sugárirányú nyomásváltozást:
𝑑𝑝
𝑑𝑟= 𝜌𝑙𝑒𝑣∙𝑟∙𝜔2

Mivel a tengelybeli külső p0=105Pa nyomásról a csőben sugárirányban a nyomás
pB=2bar=2∙105Pa nyomásra nő, így a sűrűség sugárirányban ne állandó, a nyomás
függvénye, tehát a fentibe a gáztörvényt (T0=áll. esetére) beírva:

𝑑𝑝
𝑑𝑟=
𝑝
𝑅𝑙𝑒𝑣∙𝑇0
∙𝑟∙𝜔2
majd változókat szétválasztva:
𝑑𝑝
𝑝=
𝜔2
𝑅𝑙𝑒𝑣∙𝑇0
∙𝑟∙𝑑𝑟

és fentit tengelytől az R=0,2m ismert sugáron forgó „B” pontig integrálva kapjuk:
∫𝑑𝑝
𝑝
𝑝𝐴
𝑝0
= ∫
𝜔2
𝑅𝑙𝑒𝑣∙𝑇0
∙𝑟∙𝑑𝑟
𝑅𝐵
0

ln 𝑝𝐴
𝑝0
=
𝜔2
𝑅𝑙𝑒𝑣∙𝑇0
∙𝑅𝐵
2
2
Melyet a forgatás kívánt szögsebességére rendezhetünk:
𝜔= √2 ∙𝑅𝑙𝑒𝑣∙𝑇0 ∙ln 𝑝𝐴
𝑝0
𝑅𝐵
2
= √2 ∙287 ∙290,36 ∙ln 200000
100000
0,22
≅1700 1
𝑠

Ekkora szögsebesség esetén alakul ki a „B” pontban 2bar nyomás és így a gáztörvény
alapján kétszeresre növelt levegő sűrűség. (Ami triviális izoterm állapot esetén.)
𝜌𝑙𝑒𝑣,𝐵=
𝑝𝐵
𝑅𝑙𝑒𝑣∙𝑇0
=
200000
287 ∙290,36 = 2,4 𝑘𝑔
𝑚3
(Az adott gáz sűrítése mellett pl. két, kis sűrűségkülönbségű gázkomponenst is szét lehet
választani ezzel a
Képek: `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_009_img_07.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_011_img_01.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_009_img_03.png`, `public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_04gyak_2026o_peldak/page_011_img_02.png`

---
