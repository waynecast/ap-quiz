"""Pronunciation fixes: IPA for words the default phonemizer gets wrong.
Used by build_story.py on the spoken text only."""
import re
IPA = {
 "abdominopelvic": "æbdˌɑːmɪnoʊpˈɛlvɪk", "acetylcholine": "əsˌiːɾəlkˈoʊliːn", "acromegaly": "ˌækɹoʊmˈɛɡəli",
 "adenosine": "ədˈɛnəsˌiːn", "antebrachial": "ˌæntibɹˈeɪkiəl", "brachial": "bɹˈeɪkiəl",
 "apocrine": "ˈæpəkɹɪn", "eccrine": "ˈɛkɹɪn", "exocrine": "ˈɛksəkɹɪn", "basale": "bəsˈeɪli",
 "biaxial": "baɪˈæksiəl", "bilayer": "bˈaɪleɪɚ", "calcaneal": "kælkˈeɪniəl", "calcaneus": "kælkˈeɪniəs",
 "calcitonin": "kˌælsɪtˈoʊnɪn", "capitis": "kˈæpɪɾɪs", "carpometacarpal": "kˌɑːɹpoʊmˌɛɾəkˈɑːɹpəl",
 "columnar": "kəlˈʌmnɚ", "conchae": "kˈɑːŋkiː", "condyle": "kˈɑːndaɪl", "condyles": "kˈɑːndaɪlz",
 "condyloid": "kˈɑːndɪlˌɔɪd", "epicondyle": "ˌɛpɪkˈɑːndaɪl", "epicondyles": "ˌɛpɪkˈɑːndaɪlz",
 "corneum": "kˈɔːɹniəm", "cuneiforms": "kjuːnˈiːəfˌɔːɹmz", "dermis": "dˈɜːmɪs", "diaphysis": "daɪˈæfɪsɪs",
 "disaccharides": "daɪsˈækəɹˌaɪdz", "monosaccharides": "mˌɑːnoʊsˈækəɹˌaɪdz", "polysaccharides": "pˌɑːlisˈækəɹˌaɪdz",
 "distal": "dˈɪstəl", "epiphyseal": "ɪpˌɪfɪsˈiːəl", "epiphyses": "ɪpˈɪfɪsˌiːz",
 "erythropoietin": "ɪɹˌɪθɹoʊpˈɔɪɪtɪn", "exocytosis": "ˌɛksoʊsaɪtˈoʊsɪs", "fascia": "fˈæʃiə",
 "foramen": "fɚɹˈeɪmən", "foramina": "fɚɹˈæmɪnə", "glycogenolysis": "ɡlˌaɪkoʊdʒənˈɑːlɪsɪs",
 "granulosum": "ɡɹˌænjʊlˈoʊsəm", "hemidesmosomes": "hˌɛmidˈɛzməsˌoʊmz", "hemidesmosome": "hˌɛmidˈɛzməsˌoʊm",
 "homeostasis": "hˌoʊmioʊstˈeɪsɪs", "intramembranous": "ˌɪntɹəmˈɛmbɹənəs", "lacunae": "ləkjˈuːniː",
 "lamellae": "ləmˈɛliː", "lucidum": "lˈuːsɪdəm", "mediastinum": "mˌiːdiəstˈaɪnəm", "medulla": "mɪdˈʌlə",
 "meniscus": "mɪnˈɪskəs", "mortis": "mˈɔːɹɾɪs", "nociceptors": "nˌoʊsɪsˈɛptɚz",
 "norepinephrine": "nˌɔːɹɛpɪnˈɛfɹɪn", "nuclei": "nˈuːkliaɪ", "obturator": "ˈɑːbtʃɚɹˌeɪɾɚ",
 "odontoid": "oʊdˈɑːntɔɪd", "olecranal": "oʊlˈɛkɹənəl", "olecranon": "oʊlˈɛkɹənˌɑːn",
 "osteoblasts": "ˈɑːstiəblˌæsts", "osteoblast": "ˈɑːstiəblˌæst", "osteoclasts": "ˈɑːstiəklˌæsts",
 "osteoclast": "ˈɑːstiəklˌæst", "osteomalacia": "ˌɑːstioʊməlˈeɪʃə", "osteoporosis": "ˌɑːstioʊpɚɹˈoʊsɪs",
 "osteoprogenitor": "ˌɑːstioʊpɹoʊdʒˈɛnɪɾɚ", "patellar": "pətˈɛlɚ", "periosteum": "pˌɛɹiˈɑːstiəm",
 "periosteum's": "pˌɛɹiˈɑːstiəmz", "peroxisomes": "pɚɹˈɑːksɪsˌoʊmz", "phalanges": "fəlˈændʒiːz",
 "pleurae": "plˈʊɹiː", "polymerase": "pəlˈɪmɚɹˌeɪs", "popliteal": "pˌɑːplɪtˈiːəl", "prolactin": "pɹoʊlˈæktɪn",
 "sarcolemma": "sˌɑːɹkəlˈɛmə", "spinosum": "spaɪnˈoʊsəm", "synchondroses": "sˌɪŋkɑːndɹˈoʊsiːz",
 "syndesmoses": "sˌɪndɛzmˈoʊsiːz", "talocrural": "tˌeɪloʊkɹˈʊɹəl", "trabeculae": "tɹəbˈɛkjʊliː",
 "triquetrum": "tɹaɪkwˈiːtɹəm", "trochanter": "tɹoʊkˈæntɚ", "tropomyosin": "tɹˌoʊpəmˈaɪəsɪn",
 "troponin": "tɹˈoʊpənɪn", "wolff's": "wˈʊlfs",
 "amphiarthrotic": "ˌæmfiɑːɹθɹˈɑːɾɪk",
 "angiotensin": "ˌændʒioʊtˈɛnsɪn",
 "aspera": "ˈæspɚɹə",
 "avascular": "eɪvˈæskjʊlɚ",
 "calciferol": "kælsˈɪfɚɹˌɔːl",
 "cholecalciferol": "kˌoʊləkælsˈɪfɚɹˌɔːl",
 "cisternae": "sɪstˈɜːniː",
 "comminuted": "kˈɑːmɪnˌuːɾɪd",
 "covalent": "koʊvˈeɪlənt",
 "creatine": "kɹˈiːətˌiːn",
 "diarthrotic": "dˌaɪɑːɹθɹˈɑːɾɪk",
 "endochondral": "ˌɛndoʊkˈɑːndɹəl",
 "epiglottis": "ˌɛpɪɡlˈɑːɾɪs",
 "glenohumeral": "ɡlˌiːnoʊhjˈuːmɚɹəl",
 "gonadotropins": "ɡoʊnˌædəɹtɹˈoʊpɪnz",
 "hypertrophy": "haɪpˈɜːtɹəfi",
 "incus": "ˈɪŋkəs",
 "labrum": "lˈeɪbɹəm",
 "langerhans": "lˈɑːŋɚhˌɑːnz",
 "lunula": "lˈuːnjʊlə",
 "meatus": "miˈeɪɾəs",
 "papillae": "pəpˈɪliː",
 "parietal": "pəɹˈaɪəɾəl",
 "parietals": "pəɹˈaɪəɾəlz",
 "piriformis": "pˌɪɹɪfˈɔːɹmɪs",
 "prophase": "pɹˈoʊfeɪz",
 "metaphase": "mˈɛɾəfˌeɪz",
 "symphyses": "sˈɪmfɪsˌiːz",
 "trochlea": "tɹˈɑːkliə",
 "trochlear": "tɹˈɑːkliɚ",
 "thymine": "θˈaɪmiːn",
 "trachea": "tɹˈeɪkiə",
 "tracheal": "tɹˈeɪkiəl",
 "stapes": "stˈeɪpiːz",
 "squamous": "skwˈeɪməs",
 "serous": "sˈɪɹəs",
 "nucleic": "nuːklˈeɪɪk",
 "patella": "pətˈɛlə",
 "meissner's": "mˈaɪsnɚz",
 "krause": "kɹˈaʊz",
 "lysis": "lˈaɪsɪs",
 "atp": "ˌeɪtˌiːpˈiː", "pth": "ˌpiːˌtiːˈeɪtʃ", "epo": "ˌiːˌpiːˈoʊ", "adh": "ˌeɪˌdiːˈeɪtʃ",
 "adp": "ˌeɪdˌiːpˈiː",
 "er": "ˌiːˈɑːɹ",
 "ism": "ˌaɪˌɛsˈɛm",
 # --- Lecture 17: Blood (checked against Merriam-Webster Medical, US clinical) ---
 "hematopoiesis": "hˌiːmətoʊpɔɪˈiːsɪs", "hemocytoblast": "hˌiːməsˈaɪɾəblˌæst",
 "erythrocyte": "ɪɹˈɪθɹəsˌaɪt", "erythrocytes": "ɪɹˈɪθɹəsˌaɪts", "hematocrit": "hɪmˈæɾəkɹˌɪt",
 "albumin": "ælbjˈuːmɪn", "fibrinogen": "faɪbɹˈɪnədʒən", "fibrin": "fˈaɪbɹɪn",
 "anucleate": "eɪnˈuːkliət", "erythropoiesis": "ɪɹˌɪθɹoʊpɔɪˈiːsɪs",
 "erythroblastosis": "ɪɹˌɪθɹoʊblæstˈoʊsɪs", "fetalis": "fiːtˈælɪs", "diapedesis": "dˌaɪəpədˈiːsɪs",
 "granulocytes": "ɡɹˈænjəloʊsˌaɪts", "granulocyte": "ɡɹˈænjəloʊsˌaɪt",
 "agranulocytes": "eɪɡɹˈænjəloʊsˌaɪts", "agranulocyte": "eɪɡɹˈænjəloʊsˌaɪt",
 "eosinophils": "ˌiːəsˈɪnəfˌɪlz", "eosinophil": "ˌiːəsˈɪnəfˌɪl",
 "basophils": "bˈeɪsəfˌɪlz", "basophil": "bˈeɪsəfˌɪl",
 "macrophages": "mˈækɹəfˌeɪdʒɪz", "macrophage": "mˈækɹəfˌeɪdʒ",
 "thrombopoietin": "θɹˌɑːmboʊpˈɔɪɪtɪn", "proplatelets": "pɹoʊplˈeɪtlɪts",
 "hemostasis": "hˌiːməstˈeɪsɪs", "prothrombin": "pɹoʊθɹˈɑːmbɪn", "fibrinolysis": "fˌaɪbɹɪnˈɑːlɪsɪs",
 "embolus": "ˈɛmbələs", "polycythemia": "pˌɑːlisaɪθˈiːmiə", "leukocytosis": "lˌuːkəsaɪtˈoʊsɪs",
 "thrombocytopenia": "θɹˌɑːmbəsˌaɪɾəpˈiːniə", "aplastic": "eɪplˈæstɪk", "riboflavin": "ɹˈaɪbəflˌeɪvɪn",
 "vasodilator": "vˌeɪzoʊdˈaɪleɪɾɚ", "hypoxic": "haɪpˈɑːksɪk", "copd": "sˈiː ˈoʊ pˈiː dˈiː",
}
_RX = re.compile(r"(?<![A-Za-z'])(" + "|".join(sorted(map(re.escape, IPA), key=len, reverse=True)) + r")(?![A-Za-z'])", re.I)

# On-screen pronunciation guides: shown under a caption line the first time a term
# appears in an episode. Keys are singular; a plural ("-s") also matches.
RESPELL = {
 "erythrocyte": "ih-RITH-ruh-site", "leukocyte": "LOO-kuh-site", "thrombocyte": "THROM-buh-site",
 "hemopoiesis": "hee-muh-poy-EE-sis", "hematopoiesis": "hee-muh-toh-poy-EE-sis",
 "hemocytoblast": "hee-muh-SY-tuh-blast", "hematocrit": "hih-MAT-uh-krit", "albumin": "al-BYOO-min",
 "globulin": "GLOB-yuh-lin", "fibrinogen": "fy-BRIN-uh-jen", "fibrin": "FY-brin",
 "anucleate": "ay-NOO-klee-it", "biconcave": "by-KON-kayv", "hemoglobin": "HEE-muh-gloh-bin",
 "heme": "heem", "erythropoiesis": "ih-rith-roh-poy-EE-sis", "erythropoietin": "ih-rith-roh-POY-uh-tin",
 "agglutination": "uh-gloo-tuh-NAY-shun", "hemolysis": "hih-MOL-uh-sis",
 "erythroblastosis fetalis": "ih-rith-roh-blas-TOH-sis fee-TAL-is", "diapedesis": "dy-uh-puh-DEE-sis",
 "chemotaxis": "kee-moh-TAK-sis", "granulocyte": "GRAN-yuh-loh-site", "agranulocyte": "ay-GRAN-yuh-loh-site",
 "neutrophil": "NOO-truh-fil", "eosinophil": "ee-uh-SIN-uh-fil", "basophil": "BAY-suh-fil",
 "lymphocyte": "LIM-fuh-site", "monocyte": "MON-uh-site", "macrophage": "MAK-ruh-fayj",
 "histamine": "HIS-tuh-meen", "heparin": "HEP-uh-rin", "leukopoiesis": "loo-koh-poy-EE-sis",
 "thrombopoiesis": "throm-boh-poy-EE-sis", "thrombopoietin": "throm-boh-POY-uh-tin",
 "hemostasis": "hee-muh-STAY-sis", "von Willebrand": "von WIL-uh-brand", "coagulation": "koh-ag-yuh-LAY-shun",
 "prothrombin": "proh-THROM-bin", "thrombin": "THROM-bin", "fibrinolysis": "fy-bruh-NOL-uh-sis",
 "plasmin": "PLAZ-min", "thrombus": "THROM-bus", "embolus": "EM-buh-lus", "embolism": "EM-buh-liz-um",
 "anemia": "uh-NEE-mee-uh", "polycythemia": "pol-ee-sy-THEE-mee-uh", "leukemia": "loo-KEE-mee-uh",
 "thrombocytopenia": "throm-buh-sy-tuh-PEE-nee-uh", "hemophilia": "hee-muh-FIL-ee-uh",
 "hematoma": "hee-muh-TOH-muh", "phlebitis": "fluh-BY-tis",
}
_RRX = re.compile(r"(?<![A-Za-z])(" + "|".join(sorted(map(re.escape, RESPELL), key=len, reverse=True)) + r")(e?s)?(?![A-Za-z])", re.I)

def guides(text, seen):
    """Pronunciation guides for terms in text not yet in `seen` (a set, updated in place)."""
    out = []
    for m in _RRX.finditer(re.sub(r"\*\*", "", text)):
        key = m.group(1).lower()
        real = next(k for k in RESPELL if k.lower() == key)
        if real in seen: continue
        seen.add(real); out.append([real, RESPELL[real]])
    return out

def to_phonemes(text, phonemize):
    """Return a phoneme string with dictionary words swapped in, or None if no word matched."""
    parts = _RX.split(text)
    if len(parts) == 1:
        return None
    out = []
    for i, p in enumerate(parts):
        if i % 2:
            out.append(IPA[p.lower()])
        elif p.strip():
            out.append(phonemize(p).strip())
    return " ".join(x for x in out if x)
