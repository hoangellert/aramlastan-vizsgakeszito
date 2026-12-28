# ARAMLASTAN_03gyak_2026o_peldak

- **Forrás PDF:** `03_Gyakorlat/Gyakorlati_peldak/ARAMLASTAN_03gyak_2026o_peldak.pdf`
- **Kategória:** `03_Gyakorlat/Gyakorlati_peldak`
- **Oldalszám:** 10

---

## 1. oldal

3.GYAKORLAT (3. oktatási hét) ÁRAMLÁSTAN BSc

Téma:
Folytonosság (kontinuitás) tétele

Folytonosság (kontinuitás) tétele

PÉLDA (folytonosság tétele)
A mellékelt rajzon vázolt kompresszor qm=213,09 kg/óra állandó
tömegáramú levegőt szállít. A kompresszor be- illetve kiáramlási
keresztmetszeteiben a levegő nyomása és hőfoka rendre p1 ill. p2,
valamint t1 ill. t2. A résveszteség elhanyagolható.
ADATOK:

;

;
d1=65mm

d2=32,5mm;
R=287 J∙kg-1∙K-1
KÉRDÉSEK: Határozza meg a kompresszor „1” be- ill. „2” kilépő keresztmetszetein átáramló
levegő átlagsebességét és térfogatáramát!
MEGOLDÁS (a lap túloldalán is folytathatja)
A folytonosság tételének általános alakja az alábbi.
−∫𝜕𝜌
𝜕𝑡dV
𝑉
= ∫𝜌vdA
𝐴

A feltételek szerint állandó a szállított tömegáram, azaz időben állandó (stacioner) állapotról van
szó. Ezért a folytonosság tételének stacioner áramlásokra (fentiben
𝜕𝜌
𝜕𝑡= 0 esetén) érvényes
egyszerűbb alakja használható:
∫𝜌vdA
𝐴
= 0
Ez jelen esetben azt jelenti, hogy a kompresszor belépő keresztmetszetén amekkora folyadéktömeg
másodpercenként beáramlik, ugyanakkora folyadéktömeg áramlik ki másodpercenként a
kompresszor kiáramlási keresztmetszetén.
A térfogatáram:
qV = ∫
vdA
𝐴

A tömegáram:
qm = ∫
𝜌vdA
𝐴

A tömegáram a példánkban ismert qm=213,09 kg/óra értékű. Az adott keresztmetszetben a
tömegáram számítható az adott A[m2] áramlási keresztmetszetben érvényes 𝜌 [kg/m3] sűrűség, a
keresztmetszetre merőleges sebességkomponensekből számolt helyi átlagsebesség (v⦝[m/s])
segítségével:

qm=𝜌· v⦝· A

A gáz hőmérséklete és a nyomása eltérő a belépő és kilépő keresztmetszetben. A gáz sűrűsége (lásd
gáztörvény) jelen esetben olyan mértékben változik az átáramlás során, amely változás már nem
elhanyagolható mértékű. A >5% mértékű sűrűségváltozás esetén a közeget összenyomhatónak
(kompresszibilisnek) tekintjük.
Mivel a résveszteség elhanyagolható, így a kompresszor szívócső A1 belépő és a kompresszor
nyomócső A2 kilépő keresztmetszete közötti vezetékszakasz ún. áramcsőnek tekinthető. Az áramcső
bármely keresztmetszetében stacioner áramlás esetén a qm [kg/s] tömegáram állandó.
(Ha a közeg 𝜌 [kg/m3] sűrűsége változik – mint jelen esetben –, akkor a szállított qV [m3/s]
térfogatáram nem állandó, a két keresztmetszetben eltérő! Ha állandó sűrűségű lenne a folyadék,
akkor a térfogatáram is állandó lenne, nem csak a tömegáram.)
Pa
p
5
1
10
=
Pa
p
5
2
10
5.2

=
C
t

= 20
1
C
t

= 65
2
d
v
p
t
d
t
v  =?
p
1
1
1
1
2
2
2
2

---

## 2. oldal

A folytonosság tételének stacioner áramlásra felírt alakját kell használnunk. A kompresszor szívócső
A1 belépő keresztmetszet és a nyomócső A2 kilépő keresztmetszet paramétereivel felírva a
folytonosság tételét stacioner esetre az alábbit kapjuk:
∫𝜌vdA
𝐴
= 0
−ρ1 · v1,⦝· A1 + ρ2 · v2,⦝· A2 = 0
ρ1 · v1,⦝· A1 = ρ2 · v2,⦝· A2
Fenti a térfogatáramokkal felírva:
     ρ1 · q𝑉,1 = ρ2 · q𝑉,2

A levegő sűrűsége ideális gáz esetén a gáztörvénnyel a helyi p[Pa] nyomás és a T[K] hőmérséklet és
Rlev=287 [J∙kg-1∙K-1] gázállandó ismeretében számítható. (Látható a jelentős (>>5%) eltérés)
ρ1 =
p1
𝑅T1
= 105/(287∙293) = 1,1892 kg/m3
ρ1 =
p2
𝑅T2
 = 2,5∙105/(287∙338) = 2,5772 kg/m3
(Ezen értékeket sem érdemes így kerekítve használni a további számításban!)

A példában a kompresszor által szállított tömegáram adott, ismert értékű: qm=293,09kg/h, amely
1h=60min=3600s átváltás után célszerű átszámolni qm=0,08141388889kg/s alakra az eredmények
S.I. mértékegységben való megadása miatt. Mérnöki módon „kerekítettebb” (pl. qm=0,0814kg/s)
értékkel is megadható (ha végeredményként adnánk meg), de jelen esetben a további számításokat
a pontos értékkel érdemes végig vinni, hogy elkerüljük a kerekítési hibák halmozásából adódó
végeredményhibát.
A Ød1=65mm=0,065m ill. Ød2=32,5mm=0,0325m átmérőkkel adott kör keresztmetszetek nagyságai
számíthatók:
A1 =
𝑑12𝜋
4 =…………………….. m2
A2 =
𝑑22𝜋
4 =…………………….. m2
(Ezen értékeket sem érdemes kerekítve használni a további számításban!)

A kompresszor A1 be- ill. A2 kilépő keresztmetszeteiben fentiek alapján a példában megadott
tömegáram értéke alapján számíthatók az átáramló levegő qV,1 ill. qV,2 térfogatáramai:
q𝑉,1 =
q𝑚
ρ1
=
q𝑚
p1
𝑅T1
=
293,09
3600
100000
287∙293
= … m3/s
q𝑉,2 =
q𝑚
ρ2
=
293,09
3600
250000
287∙338
= … m3/s
valamint a v1,⦝ ill. v2,⦝ átlagsebességek:
v1,⦝=
q𝑉,1
A1
=
q𝑚
ρ1A1
=
q𝑚
p1
𝑅T1
∙
𝑑12𝜋
4
=
293,09
3600
100000
287∙293∙0,0652𝜋
4
= … m/s

v2,⦝=
q𝑉,2
A2
=
q𝑚
ρ2A2
=
293,09
3600
250000
287∙338∙0,03252𝜋
4
=… m/s

A későbbiekben az egyszerűség kedvéért pl. az A1 keresztmetszetbeli átlagsebességekre használt
𝐯𝟏,⦝ jelölés helyett egyszerűen a 𝐯𝟏 jelölést alkalmazzuk, de annak tudatában, hogy az adott
teljes keresztmetszetbeli, a keresztmetszetre merőleges sebességkomponensek átlagát értjük
alatta. Ugyanígy a 𝐯𝟐,⦝ jelölés helyett egyszerűen a 𝐯𝟐 jelölést alkalmazzuk.

---

## 3. oldal

PÉLDA (folytonosság tétele)
Egy A1=2m×2m négyzetes keresztmetszetű légcsatorna
egy
konfúzoron
keresztül
A2=1m×1m
négyzetes
keresztmetszetre
szűkül.
Levegő
(R=287J∙kg-1∙K-1)
áramlik a csatornában, melyről ismert, hogy a kilépő
keresztmetszetben a térfogatáram qV,2=10m3/s állandó
értékű. A csatornában elhelyezett villamos fűtőszál a
t1=17°C hőmérsékletű levegőt t2=47°C hőmérsékletűre
melegíti fel. A közeg sűrűségének számításánál
mindenhol p0 vehető. A légcsatorna fala az „1” és „2”
keresztmetszetek között zárt, nincs átáramlás rajta.
ADATOK: R=287 J∙kg-1∙K-1, p0=105Pa
KÉRDÉSEK: Számítással határozza meg
a) az A1 és A2 keresztmetszetbeli átlagsebességeket,
b) az A1 keresztmetszetbeli térfogatáramot, és
c) az áramló levegő tömegáramát!
MEGOLDÁS (a lap túloldalán is folytathatja)

A légcsatorna áramcsőnek tekinthető, stacioner áramlás esetén a qm[kg/s] tömegáram állandó az
áramcső bármely keresztmetszetében.

qm= ∙v∙A=állandó

Az „1” és „2” keresztmetszetekre felírt folytonosság tétele stacioner esetben:

1∙v1∙A1= 2∙v2∙A2
Az adott keresztmetszet és az ott érvényes átlagsebesség szorzata a qV[m3/s] térfogatáram.

Ahol a keresztmetszetbeli térfogatáramok:
qV,1 = v1∙A1
qV,2 = v2∙A2

Ezzel felírva a folytonosság tételre kapjuk:
1∙qV,1= 2∙qV,2

A levegő sűrűsége (p0=állandó esetén) a gáztörvénnyel számítható:

1=p1/(R∙T1)  p0/(R∙T1) = 1,20149 kg/m3

2=p2/(R∙T2)  p0/(R∙T2) = 1,08885 kg/m3

A kilépő keresztmetszetbeli térfogatáram qV,2=10m3/s ismert adat, ebből a kilépő közeg
átlagsebességét megkapjuk a térfogatáram és a keresztmetszet hányadosaként:

v2=qV,2/A2=10m/s.
Majd a levegő sűrűségek (lásd fent) kiszámítása után a keresett sebességek, térfogatáram és
tömegáram számíthatók:
v1=2,266m/s
qV,1=9,0625m3/s
qm=10,8885kg/s


 A1
A2
p0
fűtőszál
t1
t2

### Ábrák / képek

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_003_img_01.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_003_img_02.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_003_img_03.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_003_img_04.png)

![Ábra – 3. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_003_img_05.png)

---

## 4. oldal

PÉLDA (folytonosság tétele)
Az A1=3m×3m négyzetes belépő keresztmetszeten beszívott hideg
(t1=-3°C hőmérsékletű) levegő mennyisége ismert: 16200m3/h. A
beáramló levegőt utána egy fűtőtesttel melegítjük fel t2=78°C
hőmérsékletűre, így áramlik tovább az A2=2m×2m négyzetes
keresztmetszetű légcsatornába. Stacioner áramlás. A közeg
sűrűségének kiszámításánál mindenhol p0=105Pa vehető.
ADATOK: R=287 J∙kg-1∙K-1
KÉRDÉSEK:
a) Határozza meg az A1 és A2 keresztmetszetek átlagsebességeit!
b) Számítsa ki a A2 keresztmetszetbeli térfogatáramot!
c) Számítsa ki a levegő tömegáramát!
MEGOLDÁS (a lap túloldalán is folytathatja)

Az idom áramcsőnek tekinthető, ahol a tömegáram qm=állandó az áramcső bármely
keresztmetszetében a stacioner áramlás feltétele esetén.
A folytonosság tétele stacioner esetben:
1∙v1∙A1= 2∙v2∙A2

1∙qV,1= 2∙qV,2

Ahol a térfogatáramok:

qV,1 = v1∙A1
qV,2 = v2∙A2
A tömegáram:

qm,1 =1∙v1∙A1= 2∙v2∙A2 =qm,2

A levegő sűrűsége gáztörvénnyel számítható:

1=p1/(R∙T1) = 105/(287∙(273-3))= 1,290489 kg/m3

2=p2/(R∙T2) = 105/(287∙(273+78)=0,992684 kg/m3

Az „1” be- ill. „2” keresztmetszeteken átáramló levegő átlagsebessége és térfogatárama ill. a
tömegáram számítható.

Ismert a térfogatáram:

qV,1=16200 m3/h = 16200/3600 m3/s = 4,5 m3/s

Így ismert a sebesség

v1 = qV,1/ A1= 4,5 / 9 = 0,5 m/s

A tömegáram:

qm,1 =1∙v1∙A1=1,290489∙4,5∙9=52,2648 kg/s =qm,2

A „2” sebesség:

v2 = qm / (2∙A2)= 13,1625 m/s

A „2” térfogatáram:

qV,2 = v2∙A2= 52,65 m3/s = 189 540 m3/h

3m  3m
2m  2m



### Ábrák / képek

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_01.png)

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_02.png)

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_03.png)

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_04.png)

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_05.png)

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_06.png)

![Ábra – 4. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_004_img_07.png)

---

## 5. oldal

PÉLDA (folytonosság tétele)
Az ábrán látható H=100m magas erőművi hűtőtorony alsó,
hengerpalást
(H1=4m;
D1=40m)
alakú
A1
belépő
keresztmetszetén külső hideg (t1=-7°C) levegő áramlik be, majd a
hőcserélőn
t2=+77°C-ra
felmelegedve,
további
hőmérsékletváltozás nélkül a hűtőtorony kéményének D2=10m
átmérőjű kilépő (A2) keresztmetszetén v2=8m/s átlagsebességgel
távozik a szabadba.
FELTÉTELEK:
A levegő sűrűségének kiszámításához mindenhol p0=105Pa
vehető. Stacioner állapot. A hűtőtorony az A1 és A2
keresztmetszetek között áramcsőnek tekinthető.
ADATOK: Levegőre R = 287 J∙kg-1∙K-1
KÉRDÉSEK:
Határozza
meg
az
A1
keresztmetszetbeli
átlagsebességet, az A1 és A2 keresztmetszetbeli térfogatáramokat,
és a levegő tömegáramát!
MEGOLDÁS (a lap túloldalán is folytathatja)

Stacioner áramlás esetén a qm=állandó az áramcső bármely keresztmetszetében.

A folytonosság tétele stacioner esetben:

1∙v1∙A1= 2∙v2∙A2

1∙qV,1= 2∙qV,2

Ahol a térfogatáramok:

qV,1 = v1∙A1

qV,2 = v2∙A2

A levegő sűrűsége gáztörvénnyel számítható („A levegő sűrűségének kiszámításához mindenhol
p0=105Pa vehető.”):

1=p1/(R∙T1)≈ p0/(R∙T1)

2=p2/(R∙T2)≈ p0/(R∙T2)

A megoldás az előzőekhez hasonló. Ügyelni kell arra, hogy a A1 beáramlási keresztmetszet itt egy
H1 magasságú és K=D1 kerületű hengerpalást alakú keresztmetszet:

A1= K∙H1=D1∙∙H1

A2
A1
t1
t2


hőcserélő
H1
D1
D2
v2
A1
H1
H
D1
t1
t2

### Ábrák / képek

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_01.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_02.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_03.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_04.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_05.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_06.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_07.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_08.png)

![Ábra – 5. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_005_img_09.png)

---

## 6. oldal

PÉLDA  (folytonosság tétele)
Egy személyautó utastéri klímaventilátorának
szívóoldali
BElépő
keresztmetszetén
/ABE=100cm2/ beszívott külső /tBE=20°C/ levegő
térfogatárama qV,BE=216m3/óra. A levegőt
azonos
hőmérsékleten
három
helyen
áramoltatjuk KI az utastérbe:
„KI = a)” felfelé    (szélvédőre),
„KI = b)” középre (vezetőre, utasra) és
„KI = c)” lefelé      (lábtérbe).
Az alábbi táblázatban ismertek az utastérbe
kilépő
keresztmetszetek,
a
levegő
hőmérsékletek és kiáramlási sebességek. A
rendszer mindenhol máshol le van zárva.
LÉGBEFÚVÓK
levegő hőmérséklet
t [°C]
áramlási keresztmetszet
Ai [cm2]
átlagsebesség
v [m/s]
a)felfelé, szélvédőre
20
2db25 cm2 =  50 cm2
vKI,a=1 m/s
b)középre
20
4db25 cm2 =100 cm2
vKI,b= ?      .
c)lábtérbe
20
2db25 cm2 =  50 cm2
vKI,c=1 m/s
Feltételek: stacioner áramlás, és a sűrűség számításához mindenhol p0=105Pa vehető
ADATOK: levegőre R=287 J∙kg-1∙K-1
KÉRDÉSEK:
A)Határozza meg a vKI,b középre kifújt levegő sebességét, térfogatáramát és tömegáramát!
B)Hányszorosára változik a szélvédőre kifújt levegő sebessége, ha a középre és a lábtérbe való kiáramoltatást
teljesen lezárjuk, miközben a befúvás tömegáramát nem változtatjuk? vKI,a’=?
MEGOLDÁS (a lap túloldalán is folytathatja)

Stacioner áramlás esetén a qm=állandó egy áramcső bármely keresztmetszetében.
Itt a belépő tömegáram számítható a belépő közeg sűrűsége és a térfogatárama alapján.

A folytonosság tétele stacioner esetben:
qm,BE = qm,KI
A kilépés itt háromfelé oszlik (a, b, c):
qm,BE = qm,KI,a + qm,KI,b+ qm,KI,c

(BE∙ qV,BE )=( KI,a∙qV,KI,a )+ (KI,b∙ qV,KI,b)+(  KI,c ∙ qV,KI,c)
(BE∙v BE ∙A BE )=( KI,a∙vKI,a ∙AKI,a )+ (KI,b∙v KI,b ∙A KI,b)+(  KI,c ∙v KI,c ∙A KI,c)

Mivel a hőmérséklet és a sűrűség kiszámításához is a p0 nyomás azonos mindenhol, a sűrűség
állandó (=konst.). Ezért a folytonosság tétel a belépő és kilépő tömegáramok azonossága helyett
a belépő térfogatáram és a három (a, b, c) légbefúvón összesen kilépő térfogatáramok
azonosságára egyszerűsíthető:

qV,BE=qV,Ki,a+ qV,Ki,b+ qV,Ki,c
A sebességekkel és a keresztmetszetekkel felírva:

v BE ∙A BE =(vKI,a ∙AKI,a) + (v KI,b ∙A KI,b) + (v KI,c ∙A KI,c)

A)Fenti könnyen rendezhető az ismeretlen vki,b sebességre.

B)Ebben az esetben a megváltozott vki,a’-re is könnyen rendezhető fenti egyenlet, mivel a b) és c)
ágakat lezártuk, tehát azokon zérus a közeg áramlási sebessége. A növekedés mértéke (vki,a’/ vki,a)
is kiszámítható, mivel az volt a kérdés, hogy hányszorosára változik a levegő sebessége.

BE
KI (a)
KI (b)
KI (c)

### Ábrák / képek

![Ábra – 6. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_006_img_01.png)

![Ábra – 6. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_006_img_02.png)

![Ábra – 6. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_006_img_03.png)

![Ábra – 6. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_006_img_04.png)

![Ábra – 6. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_006_img_05.png)

---

## 7. oldal

PÉLDA (folytonosság tétele)
Felülnézetből
metszetben
látunk
egy
előadótermet,
baloldali falon egy teljesen
nyitott ablak, a jobboldalon egy
folyosóra teljesen nyitott ajtó.
Az előadóterem téglalap alakú
(Aablak=6m3m) nyitott ablakán
befúj
a
hideg
(tkülső=10⁰C),
állandó vszél=3,6km/h sebességű
és 1=60º irányú szél (ld. ábra).
A teremben ülő 100 hallgató és
a téli fűtés miatt a levegő
felmelegszik,
és
t=35⁰C
hőmérséklet-növekedés után a
folyosóra áramlik ki a nyitott
ajtón keresztül. A folyosó a
terem
falára
merőleges
tengelyű,
Afolyosó=4m2m
téglalap
keresztmetszetű
csatornának tekinthető. A terem mindenhol máshol zárt.
FELTÉTELEK: stacioner állapot, a levegő sűrűségének kiszámítása szempontjából a nyomás mindenhol
p0=105Pa értékűnek vehető.
ADATOK: levegőre R=287 J∙kg-1∙K-1;
KÉRDÉSEK:
A)Határozza meg az ablakon beáramló ill. a folyosóra ki áramló levegő adott keresztmetszetbeli
átlagsebességét, térfogatáramát és tömegáramát!
B)Határozza meg az előadóteremben a két fal között tetszőlegesen felvett, az ábrán piros szaggatott vonallal
jelzett belső keresztmetszeten átáramló közeg tömegáramát!
MEGOLDÁS

Alkalmazzuk a belépő („ablak”) keresztmetszetre és a kilépő („folyosó”) keresztmetszetre a
folytonosság tételét, változó hőmérsékletű (így változó sűrűségű) közeg, de stacioner áramlására.
qm,BE = qm,KI
BE ∙ qV,BE = KI ∙ qV,KI
Az ablak keresztmetszetén beáramló és a folyosó keresztmetszetén átáramló közeg
mennyiségének kiszámításához használjuk a térfogatáram vagy a tömegáram definícióját:
𝒒𝑽= ∫𝐯𝒅𝑨
𝑨

𝒒𝒎= ∫𝝆𝐯𝒅𝑨
𝑨

Ügyeljen arra, hogy:  𝐯∙𝒅𝑨= |𝐯| ∙|𝒅𝑨| ∙ 𝒄𝒐𝒔(𝜶) !

Afolyosó
vfolyosó
vszél
tkülső
Aablak
1
t=25ºC

### Ábrák / képek

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_007_img_01.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_007_img_02.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_007_img_03.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_007_img_04.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_007_img_05.png)

![Ábra – 7. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_007_img_06.png)

---

## 8. oldal

FELADAT (folytonosság tétele)
Egy
elszívóernyő
A1=630mm630mm
négyzetes
belépő
keresztmetszetén
óránként
2592m3
térfogatú
és
t1=t2=70°C
átlaghőmérsékletű forró levegőt szívunk el. Az elszívóernyő után a
levegő egy négyzetes (A2=A3=A4=315mm315mm) keresztmetszetű
légcsatornába jut, melyben egy hőcserélő van. A hőcserélőn
átáramolva levegőt t3=t4=35°C átlaghőmérsékletűre hűtjük le.
ADATOK: R=287 J∙kg-1∙K-1 ; A2=A3=A4;   t1=t2=70°C;  t3=t4=35°C
FELTÉTELEK: stacioner áramlás. A közeg sűrűségének kiszámításánál
mindenhol p0=105Pa vehető.
KÉRDÉSEK: Számítsa ki az A4 keresztmetszetbeli átlagsebességet és
térfogatáramot és a levegő tömegáramát!

PÉLDA  (folytonosság tétele)
Ennek a konyhai mosogatónak lefolyóját úgy
tervezték, hogy a lefolyó Aki keresztmetszetén
több víz tudjon kifolyni, mint amennyi a
csaptelepet teljesen kinyitva (Abe=210-4 m2) a
mosogatóba befolyhat. Amikor egy adott szintig
feltöltjük vízzel (ld. ábra), majd a lefolyó dugóját
kihúzzuk és ezzel együtt a vízcsapot teljesen
megnyitjuk (vbe,max=5m/s), akkor a mosogató
A=30cm40cm vízfelszíne nem emelkedhet,
hanem süllyednie kell. A vízfelszín süllyedését
lemérve 100 mm/perc értéket kapunk.
FELTÉTELEK: stacioner állapot, ideális közeg
KÉRDÉS: Mekkora a lefolyó kiáramlási keresztmetszete (Aki=?[m2]), ha vki,max=4m/s áramlási sebességet
engedünk meg a lefolyóban?
PÉLDA(folytonosság tétele)
A kádban állva 20 perc hosszú időtartamig zuhanyozunk. A Vkád=150 liter térfogatú
kád lefolyója dugóval teljesen zárt. A kezdetben üres kád a zuhanyozás alatt
teljesen megtelik vízzel (víz=1000kg/m3). Vizet csak a zuhanyrózsával eresztettünk
a kádba, állandó csapbeállítással. A zuhanyrózsán 50db, Ød=1mm átmérőjű kör
keresztmetszetű fúvóka található. A kád mellé nem folyt víz, valamint a párolgási
veszteséget és a kád vízben állva a lábaink vízben lévő térfogatát is
elhanyagolhatjuk.
FELTÉTELEK: stacioner állapot, ideális közeg
KÉRDÉSEK: Mekkora a zuhanyozás alatt a víz térfogatárama és tömegárama? Mekkora a zuhanyrózsa
fúvókáiból kiáramló víz sebessége, ha feltételezhetően mind az 50db fúvókán azonos a kiáramlási sebesség?
PÉLDA (folytonosság tétele)
Sajnos vasárnap este pontosan 20:00h-kor hazainduláskor a balatoni nyaralónk kerti locsolócsövén a csapot
elfelejtettük elzárni, így egész héten állandóan folyt a víz (víz=1000kg/m3). Következő péntek este 20:00h-
kor érünk le ismét a nyaralóhoz, amikor is azonnal elzárjuk a csapot. Tudjuk, hogy v=1,5m/s a víz
átlagsebessége a locsolócső kilépő keresztmetszetében, melynek belső átmérője Ød=25mm).
FELTÉTELEK: stacioner állapot, ideális közeg.
KÉRDÉSEK: Határozza meg a víz térfogat- és tömegáramát! Hány forint vízdíjat kell fizetnünk ezért a
feledékenységért? (Legyen bruttó 600 Ft/m3 a víz+csatornadíj egységára.)

Abe
Aki
A
vbe
vki
100mm/perc



hőcserélő


### Ábrák / képek

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_01.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_02.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_03.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_04.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_05.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_06.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_07.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_08.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_09.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_10.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_11.png)

![Ábra – 8. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_008_img_12.png)

---

## 9. oldal

PÉLDA (folytonosság tétele)

A négyzetes (ABE=1m×1m) konfúzor belépő keresztmetszetén a p0 nyomású szabadból óránként 10800m3
mennyiségű, tHIDEG=0°C hőmérsékletű hideg levegő áramlik be a radiális ventilátor kör keresztmetszetű
(ØDSZ=500mm) szívócsövébe („SZ”). A ventilátor „NY” nyomóoldalára csatlakozik egy légkezelő egység,
amelyben a hideg levegő felmelegszik (tMELEG=47°C), majd további hőmérséklet-változás nélkül N=3db,
egymással azonos AKI=500mm×100mm téglalap keresztmetszetű fúvókán azonos sebességgel áramlik ki a
szabadba.
FELTÉTELEK: Stacioner állapot. A belépés és kilépés közötti teljes vezetékszakaszon a résveszteség
elhanyagolható.
ADATOK: R=287 J∙kg-1∙K-1, a sűrűség számításánál mindenhol p0=105Pa vehető
KÉRDÉSEK (minden végeredményt S.I. mértékegységgel adjon meg!):
A)Számítsa ki az ABE belépő keresztmetszetben az átlagsebességet!
B) Számítsa ki az egyik fúvóka AKI kilépő keresztmetszeti átlagsebességet!
C) Számítsa ki a ventilátor által szállított levegő tömegáramát!

PÉLDA (folytonosság tétele)

Egy elszívórendszer áramlási irányban három, szakaszonként állandó keresztmetszetű, „I”, „II” és „III” jelű
fővezetékszakaszból, és az azokba csatlakozó három: A1, A2 és A3 keresztmetszetű szívócsőből áll. Az „I”
fővezetékszakasz baloldali vége zárt. A „III” jelű fővezetékszakasz egy légkezelőt (hőcserélőt) is tartalmaz. A
p0 nyomású külső térből a szívócsöveken rendre qV,1=1800m3/h, qV,2=2700m3/h és qV,3=3600m3/h
mennyiségű, azonos hőmérsékletű forró (tFORRÓ=75⁰C) gáz áramlik be, majd hőmérsékletváltozás nélkül a „III”
jelű szakaszba épített légkezelőbe jut, majd azon keresztülhaladva lehűl (tHIDEG=25⁰C), és így áramlik tovább a
„III” szakaszon az ábrán nem látható elszívó ventilátorig.
FELTÉTELEK: Stacioner állapot, résveszteség nincs. A sűrűség kiszámításánál mindenhol p0=105Pa vehető.
ADATOK: R=287 J∙kg-1∙K-1,
Keresztmetszetek jele:
„1”
„2”
„3”
„I”
„II”
„III”
Keresztmetszetek nagysága [m2]
0,25
0,375
0,5
0,3
0,6
1,2
KÉRDÉSEK (minden végeredményt S.I. mértékegységgel adjon meg!):
A)Számítsa ki az A2 jelű szívócsőben érvényes átlagsebességet és tömegáramot!
B)Számítsa ki a légkezelővel lehűtött hideg gáz térfogatáramát!
C)Számítsa ki a légkezelő belépési és a kilépési keresztmetszetében a forró és a hideg gáz átlagsebességét!

ABE

tHIDEG
p0
AKI

p0
légkezelő

tHIDEG        tMELEG
ventilátor
SZ
NY
ØDSZ
zárt
fővezeték
légkezelő
tFORRÓ                 tHIDEG
A1
A2
A3
„I”
„II”
„III”
p0, tFORRÓ
szívócsövek
qV,1
qV,2
qV,3

### Ábrák / képek

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_01.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_02.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_03.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_04.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_05.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_06.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_07.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_08.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_09.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_10.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_11.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_12.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_13.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_14.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_15.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_16.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_17.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_18.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_19.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_20.png)

![Ábra – 9. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_009_img_21.png)

---

## 10. oldal

PÉLDA (folytonosság tétele)
Egy légkompresszor szívóoldalán lévő kör keresztmetszetű, 50mm átmérőjű szívócsőbe beszívott 1bar
nyomású hideg levegő hőmérséklete 10⁰C. A kompresszor utáni 25mm átmérőjű, kör keresztmetszetű
nyomócsőben a 10bar nyomásra sűrített és 30⁰C-ra felmelegedett levegő óránként 7,2m3 mennyiséggel
áramlik tovább.
FELTÉTELEK: Stacioner állapot, résveszteség nincs.
ADATOK:      R=287 J∙kg-1∙K-1
KÉRDÉSEK (minden végeredményt S.I. mértékegységgel adjon meg!):
A)Határozza meg a szívócsőben érvényes átlagsebesség és térfogatáram értékét!
B)Határozza meg a nyomócsőben érvényes átlagsebesség és térfogatáram értékét!
C)Határozza meg a kompresszor által szállított levegő tömegáramát!

PÉLDA (folytonosság tétele)

Az A2=15m×21m téglalap keresztmetszetű porleválasztó kamrába a belépőoldali A1=4m×4m négyzet
keresztmetszetű vezetéken forró (t1=127⁰C) füstgáz (R=287 J∙kg-1∙K-1) áramlik be. Az osztott diffúzorral a
belépő füstgázt egyenletesen szétoszlatjuk a leválasztókamra teljes keresztmetszetében. Az ábrán jelölt A2
keresztmetszetben átáramló füstgáz mennyisége ismert: percenként 18900m3 állandó értékű; a hőmérséklete
ott már csak t2=87⁰C. Ezután a kamrából a konfúzoron kilépő füstgáz egy hőszigetelt csővezetékbe jut, így az
A3 jelű Ød3=3m átmérőjű kör csőkeresztmetszeten t3=t2=87⁰C hőmérsékletű füstgáz áramlik tovább az elszívó
ventilátor felé.
FELTÉTELEK: stacioner állapot, résveszteség nincs, a sűrűségszámítás szempontjából mindenhol p0=1bar
nyomás vehető.
KÉRDÉSEK (minden végeredményt S.I. mértékegységgel adjon meg!): Határozza meg a füstgáznak az A1, az
A2 és az A3 keresztmetszetekben érvényes átlagsebességét, térfogat- és tömegáramát!

A1
A2
A3
v2
t2
t1
t3
v1
v3
Ød3
porleválasztó kamra

### Ábrák / képek

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_010_img_01.png)

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_010_img_02.png)

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_010_img_03.png)

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_010_img_04.png)

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_010_img_05.png)

![Ábra – 10. oldal](../../../public/figures/03_Gyakorlat_Gyakorlati_peldak_ARAMLASTAN_03gyak_2026o_peldak/page_010_img_06.png)
