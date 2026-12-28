#!/usr/bin/env python3
"""
0-tokenes előszűrő és indexelő szkript az Áramlástan tananyagokhoz.

A ./extracted/*.md fájlokon futva:
- Hozzárendeli a 17 hivatalos szóbeli vizsgatételt az előadások, gyakorlatok,
  feladatgyűjtemények, korábbi vizsgasorok és fakZH-k releváns oldalaihoz.
- Kiszűri a vizsgasorok / fakZH-k ismétlődő fejléceit, és gyakorisági
  statisztikát készít a témakörökről.
- Összeállít egy tömör tartalomjegyzéket az előadásokról és gyakorlatokról.

Kimenetek: ./data/topics_map.json, ./data/exam_analysis.json,
           ./data/lectures_toc.json, ./data/prefilter_summary.md
"""

from __future__ import annotations

import json
import math
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

EXTRACTED_DIR = Path("extracted")
DATA_DIR = Path("data")

# A 17 hivatalos szóbeli vizsgatétel (2026-2027-I.) + keresési kulcsszavak
TOPICS: list[dict] = [
    {
        "id": 1,
        "title": "Ideális és valós folyadékok, Newton viszkozitási törvénye",
        "requires_derivation": False,
        "prompt": "Definiálja az ideális folyadék fogalmát, hasonlítsa össze a valós és ideális folyadékokat! Cseppfolyós és légnemű közegek tulajdonságainak összehasonlítása. Ismertesse vázlatrajzzal és magyarázza Newton viszkozitási törvényét!",
        "keywords": ["ideális folyadék", "valós folyadék", "viszkozitás", "newton", "csúsztatófeszültség", "dinamikai viszkozitás", "kinematikai viszkozitás", "cseppfolyós", "légnemű", "összenyomhatóság", "súrlódásmentes"],
    },
    {
        "id": 2,
        "title": "Lagrange- és Euler-leírás, gyorsulás, áramlástani fogalmak",
        "requires_derivation": False,
        "prompt": "Folyadékmozgás Lagrange- és Euler-féle leírása. Elemi folyadékrészecske mozgása (transzláció, deformáció, rotáció). Magyarázza a teljes, a lokális és a konvektív gyorsulás fogalmát! Definiálja a pálya, áramvonal, nyomvonal, áramfelület, áramcső, valamint a stacioner/instacioner áramlás fogalmát!",
        "keywords": ["lagrange", "euler-féle", "transzláció", "deformáció", "rotáció", "lokális gyorsulás", "konvektív", "substanciális", "szubsztanciális", "pálya", "áramvonal", "nyomvonal", "áramfelület", "áramcső", "stacioner", "instacioner"],
    },
    {
        "id": 3,
        "title": "Folytonosság (kontinuitás) tétele",
        "requires_derivation": True,
        "prompt": "Vezesse le a folytonosság (kontinuitás) tételét! Fizikai alapelv, érvényességi feltételek, általános integrál és differenciál alak. Magyarázza a tagok jelentését! Folytonosság tétel egyszerűsített alakjai: stacioner áramlás és összenyomhatatlan közeg feltétel esetén. Alkalmazza a folytonosság tételét áramcsőre!",
        "keywords": ["folytonosság", "kontinuitás", "tömegmegmaradás", "divergencia", "térfogatáram", "tömegáram", "áramcső", "ellenőrző felület", "ellenőrző térfogat"],
    },
    {
        "id": 4,
        "title": "Euler-egyenlet és természetes koordináta-rendszer",
        "requires_derivation": True,
        "prompt": "Vezesse le az Euler-egyenletet! Fizikai alapelv és érvényességi feltételek ismertetése. Magyarázza el az egyenlet tagjainak jelentését! Ismertesse az Euler-egyenlet természetes koordináta-rendszerben felírt normális irányú komponens-egyenletét és annak gyakorlati műszaki alkalmazásait!",
        "keywords": ["euler-egyenlet", "euler egyenlet", "természetes koordináta", "normális irány", "görbületi sugár", "nyomásgradiens", "térerősség", "centripetális", "centrifugális", "súrlódásmentes"],
    },
    {
        "id": 5,
        "title": "Hidrosztatika alapegyenlete és erőterek",
        "requires_derivation": False,
        "prompt": "Írja fel a hidrosztatika alapegyenletét és ismertesse a tagok jelentését, fizikai alapelvet és érvényességi feltételeket. Mutassa meg az egyenlet megoldását összenyomhatatlan közegre! Erőterek jellemzése (térerősségvektor, skalár potenciál), térerősségvektor és a folyadékfelszín ill. nyomásgradiens kapcsolata.",
        "keywords": ["hidrosztatika", "hidrosztatikai", "alapegyenlet", "térerősség", "potenciál", "folyadékfelszín", "nyomóerő", "felhajtóerő", "archimedes", "pascal", "sík felület", "gát", "csapóajtó", "szilárdtest"],
    },
    {
        "id": 6,
        "title": "Légköri nyomás magasság szerinti változása",
        "requires_derivation": True,
        "prompt": "Vezesse le és ismertesse a légköri nyomás magasság szerinti változását kifejező összefüggést a) összenyomhatatlan közeg feltétel és b) izotermikus atmoszféra feltétel esetén! Rajzolja fel jellegre helyesen ezen feltételek esetén a nyomás magasság szerinti változását!",
        "keywords": ["légköri nyomás", "izotermikus", "atmoszféra", "barometrikus", "magasság", "gáztörvény", "politropikus", "exponenciális"],
    },
    {
        "id": 7,
        "title": "Bernoulli-egyenlet (stacioner és instacioner)",
        "requires_derivation": True,
        "prompt": "Az Euler-egyenletből kiindulva vezesse le a Bernoulli-egyenlet általános alakját! Fizikai alapelv és érvényességi feltételek ismertetése. Elemezze az egyes tagok jelentését, és mutassa meg elhagyásuk, átalakításuk feltételeit és egyszerűsített alakjait! Stacioner és instacioner áramlásokra felírt alak értelmezése.",
        "keywords": ["bernoulli", "stacioner", "instacioner", "torlónyomás", "statikus nyomás", "dinamikus nyomás", "pitot", "prandtl", "venturi", "torricelli", "energiamegmaradás", "össznyomás"],
    },
    {
        "id": 8,
        "title": "Örvénytételek (Thomson/Kelvin, Helmholtz I. és II.)",
        "requires_derivation": False,
        "prompt": "Írja fel és ismertesse az örvénytételek (Thomson (Lord Kelvin) tétel, Helmholtz I. és Helmholtz II. tételek) fizikai jelentését és adja meg milyen feltételek esetén érvényesek! Magyarázatát illusztrálja vázlatrajzzal!",
        "keywords": ["örvény", "örvénytétel", "thomson", "kelvin", "helmholtz", "cirkuláció", "örvénycső", "örvényvonal", "örvényszál", "örvényerősség", "potenciálos"],
    },
    {
        "id": 9,
        "title": "Impulzustétel általános integrál alakja",
        "requires_derivation": False,
        "prompt": "Írja fel és értelmezze az impulzustétel általános integrál alakját! Fizikai alapelv és érvényességi feltételek ismertetése. Magyarázza az egyenlet tagjainak jelentését, illetve elhagyásuk, átalakításuk feltételeit! Ismertesse az impulzustétel alkalmazását abban az esetben, ha szilárd test van az ellenőrző felületen belül!",
        "keywords": ["impulzustétel", "impulzus", "lendület", "ellenőrző felület", "ellenőrző térfogat", "támasztóerő", "reakcióerő", "vízsugár", "lapát", "könyök", "szilárd test"],
    },
    {
        "id": 10,
        "title": "Légcsavar sugárelmélete és szélturbina (Betz)",
        "requires_derivation": True,
        "prompt": "Légcsavar sugárelmélete: vezesse le impulzustétel segítségével a légcsavaron átáramló közeg átlagos átáramlási sebességére vonatkozó összefüggést! Ismertesse a légcsavar tolóerejének és a szélturbina elméleti maximális teljesítményének számítását!",
        "keywords": ["légcsavar", "sugárelmélet", "tolóerő", "szélturbina", "betz", "propeller", "rotor", "aktuátor"],
    },
    {
        "id": 11,
        "title": "Borda-Carnot hirtelen keresztmetszet-növekedés",
        "requires_derivation": True,
        "prompt": "Vezesse le a hirtelen keresztmetszet-növekedés (Borda-Carnot idom) nyomásveszteségét impulzustétel segítségével! Ismertesse a levezetés során alkalmazott feltételeket és magyarázza a levezetés lépéseit!",
        "keywords": ["borda", "carnot", "borda-carnot", "hirtelen keresztmetszet", "keresztmetszet-növekedés", "bővület", "kiszélesedés", "veszteség"],
    },
    {
        "id": 12,
        "title": "Valós közeg mozgásegyenlete és Navier-Stokes egyenlet",
        "requires_derivation": False,
        "prompt": "Írja fel a valós közegre vonatkozó mozgásegyenlet általános alakját, ismertesse a fizikai alapelvet és érvényességi feltételeket. Magyarázza az egyenlet tagjainak jelentését! Írja fel a Navier-Stokes egyenletet és ismertesse az érvényességi feltételeit, magyarázza az általános mozgásegyenlettől való eltéréseket!",
        "keywords": ["navier-stokes", "navier", "stokes", "mozgásegyenlet", "feszültségtenzor", "newton-féle", "inpresszibilis", "valós közeg", "laplace"],
    },
    {
        "id": 13,
        "title": "Navier-Stokes dimenziótlanítása és hasonlóság",
        "requires_derivation": False,
        "prompt": "Ismertesse a Navier-Stokes egyenlet egyik pl. x irányban felírt komponensegyenletének dimenziótlanítását! Ismertesse az így kapott hasonlósági számokat! Ismertesse az áramlások hasonlóságának feltételeit!",
        "keywords": ["dimenziótlan", "hasonlóság", "hasonlósági szám", "strouhal", "euler-szám", "froude", "reynolds", "mach", "modell", "méretezés", "átskálázás"],
    },
    {
        "id": 14,
        "title": "Határréteg-áramlás és határréteg leválás",
        "requires_derivation": False,
        "prompt": "Határréteg-áramlás jellemzése (sebességprofil, fali csúsztatófeszültség meghatározása, határréteg-vastagság definíciója, lamináris/turbulens határréteg tulajdonságai, Reynolds-szám). Határréteg leválás kialakulásának feltételei, a határréteg leválás elkerülésének / megszüntetésének különböző módjai.",
        "keywords": ["határréteg", "leválás", "sebességprofil", "lamináris", "turbulens", "fali csúsztatófeszültség", "blasius", "prandtl", "átmeneti", "kiszívás", "befúvás"],
    },
    {
        "id": 15,
        "title": "Veszteséges (kibővített) Bernoulli-egyenlet és veszteségtényező",
        "requires_derivation": False,
        "prompt": "Írja fel és értelmezze a súrlódási veszteségeket figyelembe vevő taggal kibővített Bernoulli-egyenletet! Fizikai alapelv, érvényességi feltételek. Magyarázza az egyenlet tagjainak jelentését. A veszteségtényező definíciója. Különböző hidraulikai elemekre a nyomásveszteség és a veszteségtényező értelmezése.",
        "keywords": ["kibővített bernoulli", "veszteséges bernoulli", "veszteségtényező", "nyomásveszteség", "helyi veszteség", "idom", "szelep", "szivattyú", "csőrendszer", "szállítási magasság", "jelleggörbe", "munkapont"],
    },
    {
        "id": 16,
        "title": "Csősúrlódási tényező, Moody-diagram, egyenértékű átmérő",
        "requires_derivation": False,
        "prompt": "Ismertesse egyenes vezeték csősúrlódási tényezőjének és nyomásveszteségének meghatározását lamináris és turbulens áramlás esetén, kör és nem kör keresztmetszetű vezeték esetén, hidraulikailag sima és érdes belső falú vezeték esetén. Egyenértékű átmérő. Reynolds-szám. Moody-diagram használata.",
        "keywords": ["csősúrlódás", "moody", "egyenértékű átmérő", "hidraulikus átmérő", "érdes", "sima", "hagen-poiseuille", "poiseuille", "darcy", "weisbach", "nikuradse", "blasius", "colebrook", "relatív érdesség", "csővezeték", "lambda"],
    },
    {
        "id": 17,
        "title": "Aerodinamikai erők, erőtényezők, siklószám",
        "requires_derivation": False,
        "prompt": "Áramlásba helyezett testre ható aerodinamikai erővektor iránykomponenseinek, illetve a nyomásból ill. súrlódásból származó összetevőinek ismertetése. Erőtényezők, nyomástényező, fali (bőr) súrlódási tényező, siklószám, ellenállásfelület, aerodinamikai veszteségteljesítmény. Magyarázza egy tetszőleges alakú áramlásba helyezett testre ható erő komponenseit a felületi nyomáseloszlás és az áramvonalak alapján!",
        "keywords": ["aerodinamikai", "ellenállás", "felhajtóerő", "erőtényező", "ellenállástényező", "nyomástényező", "siklószám", "ellenállásfelület", "veszteségteljesítmény", "szárny", "profil", "áramvonal", "kármán", "nyomáseloszlás", "cw", "cd", "cl"],
    },
]

# Ismétlődő vizsga/fakZH fejléc- és sablon-minták
BOILERPLATE_PATTERNS = [
    re.compile(r"minden feladat.*pont", re.I),
    re.compile(r"neptun\s*k[óo]d", re.I),
    re.compile(r"el[éé]rhet[őo]\s*max", re.I),
    re.compile(r"nyomtatott\s*nagybet", re.I),
    re.compile(r"bme\s*g[ée]p[ée]szm[ée]rn[öo]ki", re.I),
    re.compile(r"[áa]raml[áa]stan\s*tansz[ée]k", re.I),
    re.compile(r"nem\s*tal[áa]lhat[óo]\s*kinyerhet[őo]\s*sz[öo]veg", re.I),
    re.compile(r"^!\[.*\]\(.*\)$"),
    re.compile(r"^###?\s*(ábrák|képek)", re.I),
    re.compile(r"^[-*]\s*\*\*(forrás pdf|kategória|oldalszám):\*\*", re.I),
    re.compile(r"^---$"),
]

PAGE_SPLIT_RE = re.compile(r"^##\s+(\d+)\.\s+oldal\s*$", re.MULTILINE)
IMG_REF_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")


def normalize_for_match(text: str) -> str:
    """Kisbetűs, ékezetmentesített normalizálás rugalmas kulcsszó-kereséshez."""
    text = text.lower()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"\s+", " ", text)
    return text


def parse_md_pages(md_path: Path) -> list[dict]:
    """Oldalakra bontja a kinyert Markdown fájlt."""
    content = md_path.read_text(encoding="utf-8")
    parts = PAGE_SPLIT_RE.split(content)
    pages: list[dict] = []
    # parts: [header, page_num_1, body_1, page_num_2, body_2, ...]
    for i in range(1, len(parts), 2):
        page_num = int(parts[i])
        raw_body = parts[i + 1]
        images = IMG_REF_RE.findall(raw_body)
        # Szöveg tisztítása képlinkektől és "### Ábrák / képek" szekciótól
        text_only = re.sub(r"###\s+Ábrák\s*/\s*képek[\s\S]*$", "", raw_body).strip()
        text_only = text_only.replace("_Nem található kinyerhető szöveg ezen az oldalon._", "").strip()
        text_only = re.sub(r"\n?---\s*$", "", text_only).strip()
        pages.append(
            {
                "page": page_num,
                "text": text_only,
                "norm": normalize_for_match(text_only),
                "image_count": len(images),
                "images": images,
            }
        )
    return pages


def extract_page_title(text: str) -> str:
    """Kinyeri egy dia/oldal első értelmes sorát címként."""
    for line in text.split("\n"):
        s = line.strip()
        if len(s) >= 3 and not s.isdigit() and not re.match(r"^[\d\s./-]+$", s):
            if any(p.search(s) for p in BOILERPLATE_PATTERNS):
                continue
            return s[:120]
    return ""


def score_text_for_topic(norm_text: str, norm_keywords: list[tuple[str, str]]) -> tuple[float, list[str]]:
    """Visszaadja a (pontszám, talált_kulcsszavak) párost egy oldalra/feladatra."""
    if not norm_text:
        return 0.0, []
    matched: list[str] = []
    score = 0.0
    for orig_kw, norm_kw in norm_keywords:
        count = norm_text.count(norm_kw)
        if count > 0:
            matched.append(orig_kw)
            # Többszavas kulcsszavak erősebb súlyt kapnak, log-csillapítással
            weight = 2.0 if " " in norm_kw else 1.0
            score += weight * (1.0 + math.log(count))
    return round(score, 2), matched


def strip_boilerplate_lines(text: str) -> str:
    out = []
    for line in text.split("\n"):
        s = line.strip()
        if not s:
            continue
        if any(p.search(s) for p in BOILERPLATE_PATTERNS):
            continue
        out.append(s)
    return "\n".join(out)


def main() -> int:
    if not EXTRACTED_DIR.exists():
        print("Hiba: ./extracted mappa nem található.")
        return 1

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Normalizált kulcsszavak előkészítése
    topic_kw_map = {
        t["id"]: [(kw, normalize_for_match(kw)) for kw in t["keywords"]]
        for t in TOPICS
    }

    md_files = sorted(EXTRACTED_DIR.rglob("*.md"))
    print(f"Indexelendő Markdown fájlok: {len(md_files)}", flush=True)

    lectures_toc: list[dict] = []
    practice_toc: list[dict] = []

    # Topic -> category -> list of page hits
    topic_hits: dict[int, dict[str, list[dict]]] = {
        t["id"]: defaultdict(list) for t in TOPICS
    }

    exam_docs: list[dict] = []
    fakzh_docs: list[dict] = []
    exam_topic_freq: Counter[int] = Counter()
    fakzh_topic_freq: Counter[int] = Counter()
    exam_keyword_freq: Counter[str] = Counter()

    boilerplate_lines_removed = 0
    total_pages_indexed = 0

    for md_path in md_files:
        rel_md = md_path.relative_to(EXTRACTED_DIR).as_posix()
        pages = parse_md_pages(md_path)
        total_pages_indexed += len(pages)

        if rel_md.startswith("02_Elmelet/Eloadasok/"):
            cat_key = "lectures"
            lectures_toc.append(
                {
                    "file": rel_md,
                    "pages": len(pages),
                    "total_images": sum(p["image_count"] for p in pages),
                    "slides": [
                        {
                            "page": p["page"],
                            "title": extract_page_title(p["text"]),
                            "chars": len(p["text"]),
                            "images": p["image_count"],
                        }
                        for p in pages
                    ],
                }
            )
        elif rel_md.startswith("02_Elmelet/"):
            cat_key = "notes"
        elif rel_md.startswith("03_Gyakorlat/Gyakorlati_peldak/"):
            cat_key = "practice_sheets"
            practice_toc.append(
                {
                    "file": rel_md,
                    "pages": len(pages),
                    "total_images": sum(p["image_count"] for p in pages),
                    "pages_info": [
                        {
                            "page": p["page"],
                            "title": extract_page_title(p["text"]),
                            "chars": len(p["text"]),
                            "images": p["image_count"],
                        }
                        for p in pages
                    ],
                }
            )
        elif rel_md.startswith("03_Gyakorlat/Feladatgyujtemenyek/"):
            cat_key = "exercise_books"
        elif rel_md.startswith("05_Vizsga/Korabbi_minta_vizsgasorok/"):
            cat_key = "past_exams"
        elif rel_md.startswith("06_Fakultativ_ZH/"):
            cat_key = "fakzh"
        else:
            cat_key = "other"

        # Oldalszintű pontozás minden tételhez
        for p in pages:
            if not p["norm"]:
                continue
            for t in TOPICS:
                sc, matched = score_text_for_topic(p["norm"], topic_kw_map[t["id"]])
                if sc >= 2.0 or len(matched) >= 2:
                    topic_hits[t["id"]][cat_key].append(
                        {
                            "file": rel_md,
                            "page": p["page"],
                            "score": sc,
                            "matched": matched,
                            "title": extract_page_title(p["text"]),
                            "images": p["image_count"],
                        }
                    )

        # Vizsgasor / fakZH teljes dokumentum elemzés
        if cat_key in ("past_exams", "fakzh"):
            full_raw = "\n".join(p["text"] for p in pages)
            raw_line_count = len([l for l in full_raw.split("\n") if l.strip()])
            cleaned = strip_boilerplate_lines(full_raw)
            clean_line_count = len([l for l in cleaned.split("\n") if l.strip()])
            boilerplate_lines_removed += max(0, raw_line_count - clean_line_count)

            norm_full = normalize_for_match(cleaned)
            matched_topics: list[dict] = []
            for t in TOPICS:
                sc, matched = score_text_for_topic(norm_full, topic_kw_map[t["id"]])
                if sc >= 2.0 or len(matched) >= 2:
                    matched_topics.append({"id": t["id"], "score": sc, "matched": matched})
                    if cat_key == "past_exams":
                        exam_topic_freq[t["id"]] += 1
                    else:
                        fakzh_topic_freq[t["id"]] += 1
                    for kw in matched:
                        exam_keyword_freq[kw] += 1

            matched_topics.sort(key=lambda x: x["score"], reverse=True)
            year_match = re.search(r"/(20\d{2})/", rel_md)
            year = year_match.group(1) if year_match else ("2026" if "2026-2027-I" in rel_md else "ismeretlen")

            doc_summary = {
                "file": rel_md,
                "year": year,
                "pages": len(pages),
                "images": sum(p["image_count"] for p in pages),
                "cleaned_chars": len(cleaned),
                "topic_ids": [mt["id"] for mt in matched_topics[:8]],
                "top_topics": matched_topics[:6],
                "snippet": cleaned[:350].replace("\n", " "),
            }
            if cat_key == "past_exams":
                exam_docs.append(doc_summary)
            else:
                fakzh_docs.append(doc_summary)

    # topics_map.json összeállítása (top találatok kategóriánként)
    topics_output: list[dict] = []
    for t in TOPICS:
        tid = t["id"]
        hits = topic_hits[tid]

        def top_n(key: str, n: int) -> list[dict]:
            items = sorted(hits.get(key, []), key=lambda x: x["score"], reverse=True)
            return items[:n]

        topics_output.append(
            {
                "id": tid,
                "title": t["title"],
                "requires_derivation": t["requires_derivation"],
                "prompt": t["prompt"],
                "keywords": t["keywords"],
                "exam_doc_hits": exam_topic_freq[tid],
                "fakzh_doc_hits": fakzh_topic_freq[tid],
                "total_doc_hits": exam_topic_freq[tid] + fakzh_topic_freq[tid],
                "sources": {
                    "lectures": top_n("lectures", 10),
                    "notes": top_n("notes", 5),
                    "practice_sheets": top_n("practice_sheets", 6),
                    "exercise_books": top_n("exercise_books", 8),
                },
            }
        )

    (DATA_DIR / "topics_map.json").write_text(
        json.dumps(
            {
                "total_topics": len(TOPICS),
                "total_pages_indexed": total_pages_indexed,
                "topics": topics_output,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    (DATA_DIR / "lectures_toc.json").write_text(
        json.dumps(
            {
                "lectures": lectures_toc,
                "practice_sheets": practice_toc,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # Témakörök gyakorisági rangsora
    topic_ranking = sorted(
        [
            {
                "id": t["id"],
                "title": t["title"],
                "requires_derivation": t["requires_derivation"],
                "exam_docs": exam_topic_freq[t["id"]],
                "fakzh_docs": fakzh_topic_freq[t["id"]],
                "total": exam_topic_freq[t["id"]] + fakzh_topic_freq[t["id"]],
            }
            for t in TOPICS
        ],
        key=lambda x: x["total"],
        reverse=True,
    )

    (DATA_DIR / "exam_analysis.json").write_text(
        json.dumps(
            {
                "summary": {
                    "past_exams_count": len(exam_docs),
                    "fakzh_count": len(fakzh_docs),
                    "boilerplate_lines_removed": boilerplate_lines_removed,
                },
                "topic_frequency_ranking": topic_ranking,
                "top_keywords": [
                    {"keyword": kw, "doc_hits": cnt}
                    for kw, cnt in exam_keyword_freq.most_common(40)
                ],
                "past_exams": exam_docs,
                "fakzh": fakzh_docs,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    # Rövid emberi összefoglaló
    md_lines = [
        "# Áramlástan előszűrési összefoglaló (0 token)",
        "",
        f"- **Indexelt Markdown fájlok:** {len(md_files)}",
        f"- **Indexelt oldalak összesen:** {total_pages_indexed}",
        f"- **Előadás diasorok:** {len(lectures_toc)} db",
        f"- **Gyakorlati példa pdf-ek:** {len(practice_toc)} db",
        f"- **Korábbi vizsgasorok:** {len(exam_docs)} db",
        f"- **Korábbi/idei fakZH-k:** {len(fakzh_docs)} db",
        f"- **Kiszűrt sablon/fejléc sorok (vizsgák + fakZH-k):** {boilerplate_lines_removed} sor",
        "",
        "## Hivatalos szóbeli tételek és vizsgagyakoriság",
        "",
        "| # | Tétel | Levezetés | Vizsgasor (/31) | fakZH (/25) | Össz. | Legfőbb előadás források |",
        "| ---: | --- | :---: | ---: | ---: | ---: | --- |",
    ]
    for item in topic_ranking:
        t_full = next(x for x in topics_output if x["id"] == item["id"])
        lecs = t_full["sources"]["lectures"][:3]
        lec_str = ", ".join(
            f"{re.search(r'S2026E\\d+', l['file']).group(0) if re.search(r'S2026E\\d+', l['file']) else Path(l['file']).stem} p.{l['page']}"
            for l in lecs
        ) or "—"
        deriv = "IGEN" if item["requires_derivation"] else "nem"
        md_lines.append(
            f"| {item['id']} | {item['title']} | {deriv} | {item['exam_docs']} | {item['fakzh_docs']} | {item['total']} | {lec_str} |"
        )

    md_lines.extend(
        [
            "",
            "## Kötelező levezetések (szóbeli <40% automatikus bukás, ha hiányzik)",
            "",
        ]
    )
    for t in TOPICS:
        if t["requires_derivation"]:
            md_lines.append(f"- **{t['id']}. tétel:** {t['title']}")

    md_lines.extend(
        [
            "",
            "## Leggyakoribb kulcsszavak a vizsgasorokban és fakZH-kban (top 20)",
            "",
        ]
    )
    for kw, cnt in exam_keyword_freq.most_common(20):
        md_lines.append(f"- `{kw}`: {cnt} dokumentum")

    (DATA_DIR / "prefilter_summary.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(
        f"Kész! {len(TOPICS)} tétel feltérképezve, {boilerplate_lines_removed} sablonsor kiszűrve. "
        f"Összefoglaló: data/prefilter_summary.md"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
