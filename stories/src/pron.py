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
 "rh": "ˈɑːɹ ˈeɪtʃ", "hilum": "hˈaɪləm",
 "vasodilation": "vˌeɪzoʊdaɪlˈeɪʃən", "vasoconstriction": "vˌeɪzoʊkənstɹˈɪkʃən",
 "vasoconstrictor": "vˌeɪzoʊkənstɹˈɪktɚ",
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
 "vasodilator": "vˌeɪzoʊdˈaɪleɪɾɚ", "hypoxic": "haɪpˈɑːksɪk",
 # --- Lectures 18-22: heart, vessels, lymphatic & immune ---
 "carneae": "kˈɑːɹniˌiː", "tendineae": "tɛndˈɪniˌiː", "tricuspid": "tɹaɪkˈʌspɪd", "mitral": "mˈaɪtɹəl",
 "cava": "kˈeɪvə", "tamponade": "tˌæmpənˈeɪd", "sinoatrial": "sˌaɪnoʊˈeɪtɹiəl", "purkinje": "pɚkˈɪndʒi",
 "autorhythmicity": "ˌɔːɾoʊɹɪθmˈɪsᵻɾi", "arrhythmia": "əɹˈɪθmiə", "arrhythmias": "əɹˈɪθmiəz",
 "systole": "sˈɪstəli", "diastole": "daɪˈæstəli", "amitotic": "ˌeɪmaɪtˈɑːɾɪk", "inotropic": "ˌɪnətɹˈoʊpɪk",
 "natriuretic": "nˌeɪtɹiːjʊɹˈɛɾɪk", "baroreceptors": "bˌæɹoʊɹɪsˈɛptɚz", "chemoreceptors": "kˌiːmoʊɹɪsˈɛptɚz",
 "vasomotor": "vˌeɪzoʊmˈoʊɾɚ", "hypovolemic": "hˌaɪpoʊvoʊlˈiːmɪk", "adventitia": "ˌædvɛntˈɪʃiə",
 "sinusoidal": "sˌaɪnəsˈɔɪdəl", "brachiocephalic": "bɹˌeɪkioʊsəfˈælɪk", "palmar": "pˈælmɚ",
 "azygos": "ˈæzɪɡəs", "hemiazygos": "hˌɛmiˈæzɪɡəs", "celiac": "sˈiːliˌæk", "gonadal": "ɡoʊnˈædəl",
 "dorsalis": "dɔːɹsˈælɪs", "pedis": "pˈiːdɪs", "saphenous": "səfˈiːnəs", "lymphedema": "lˌɪmfədˈiːmə",
 "cisterna": "sɪstˈɜːnə", "chyli": "kˈaɪli", "peyer's": "pˈaɪɚz", "pharyngeal": "fəɹˈɪndʒiəl",
 "palatine": "pˈælətˌaɪn", "kinins": "kˈaɪnɪnz", "inguinal": "ˈɪŋɡwɪnəl",
 "bronchomediastinal": "bɹˌɑːŋkoʊmˌiːdiəstˈaɪnəl",
 # --- Lectures 23-26: digestive, nutrition, respiratory ---
 "muscularis": "mˌʌskjʊlˈɛɹɪs", "orbicularis": "ɔːɹbˌɪkjʊlˈɛɹɪs", "buccinator": "bˈʌksɪnˌeɪɾɚ",
 "lamina": "lˈæmɪnə", "propria": "pɹˈoʊpɹiə", "peritoneum": "pˌɛɹɪtənˈiːəm", "peritoneal": "pˌɛɹɪtənˈiːəl",
 "parotid": "pəɹˈɑːɾɪd", "sublingual": "sʌblˈɪŋɡwəl", "nasopharynx": "nˌeɪzoʊfˈæɹɪŋks",
 "oropharynx": "ˌɔːɹoʊfˈæɹɪŋks", "laryngopharynx": "ləɹˌɪŋɡoʊfˈæɹɪŋks", "esophageal": "ɪsˌɑːfədʒˈiːəl",
 "hiatal": "haɪˈeɪɾəl", "chyme": "kˈaɪm", "pylorus": "paɪlˈɔːɹəs", "rugae": "ɹˈuːdʒiː",
 "pepsinogen": "pɛpsˈɪnədʒən", "cholecystokinin": "kˌoʊləsˌɪstəkˈaɪnɪn", "secretin": "sɪkɹˈiːtɪn",
 "duodenum": "dˌuːədˈiːnəm", "jejunum": "dʒɪdʒˈuːnəm", "ileum": "ˈɪliəm", "ileocecal": "ˌɪlioʊsˈiːkəl",
 "plicae": "plˈaɪsiː", "circulares": "sˌɜːkjʊlˈɛɹiːz", "cecum": "sˈiːkəm", "flexure": "flˈɛkʃɚ",
 "teniae": "tˈiːniˌiː", "coli": "kˈoʊlaɪ", "bilirubin": "bˌɪlɪɹˈuːbɪn", "trypsinogen": "tɹɪpsˈɪnədʒən",
 "chymotrypsinogen": "kˌaɪmoʊtɹɪpsˈɪnədʒən", "procarboxypeptidase": "pɹˌoʊkɑːɹbˌɑːksipˈɛptɪdˌeɪs",
 "pancreatitis": "pˌæŋkɹiətˈaɪɾɪs", "lysine": "lˈaɪsiːn", "tryptophan": "tɹˈɪptəfˌæn", "valine": "vˈeɪliːn",
 "linolenic": "lˌɪnəlˈɛnɪk", "linoleic": "lˌɪnəlˈeɪɪk", "catabolism": "kətˈæbəlˌɪzəm",
 "anabolism": "ənˈæbəlˌɪzəm", "lipolysis": "lɪpˈɑːlɪsɪs", "hypothalamus": "hˌaɪpoʊθˈæləməs",
 "nares": "nˈɛɹiːz", "meatuses": "miˈeɪɾəsɪz", "paranasal": "pˌæɹənˈeɪzəl", "glottis": "ɡlˈɑːɾɪs",
 "carina": "kəɹˈaɪnə", "alveoli": "ælvˈiːəlaɪ", "alveolus": "ælvˈiːələs", "alveolar": "ælvˈiːəlɚ",
 "surfactant": "sɚfˈæktənt", "pleura": "plˈʊɹə", "sternocleidomastoid": "stˌɜːnoʊklˌaɪdoʊmˈæstɔɪd",
 "pectoralis": "pˌɛktəɹˈælɪs",
 # --- Lectures 27-32: urinary, reproductive, pregnancy, genetics ---
 "retroperitoneal": "ɹˌɛtɹoʊpˌɛɹɪtənˈiːəl", "perirenal": "pˌɛɹɪɹˈiːnəl", "calyces": "kˈælɪsiːz",
 "glomerulus": "ɡloʊmˈɛɹjʊləs", "glomerular": "ɡloʊmˈɛɹjʊlɚ", "juxtaglomerular": "dʒˌʌkstəɡloʊmˈɛɹjʊlɚ",
 "henle": "hˈɛnli", "urethra": "jʊɹˈiːθɹə", "urethral": "jʊɹˈiːθɹəl", "ureters": "jˈʊɹɪɾɚz", "ureter": "jˈʊɹɪɾɚ",
 "uric": "jˈʊɹɪk", "creatinine": "kɹiˈæɾɪniːn", "angiotensinogen": "ˌændʒioʊtɛnsˈɪnədʒən", "renin": "ɹˈiːnɪn",
 "aldosterone": "ældˈɑːstɚɹˌoʊn", "vasopressin": "vˌeɪzoʊpɹˈɛsɪn", "diuretic": "dˌaɪjʊɹˈɛɾɪk",
 "diuretics": "dˌaɪjʊɹˈɛɾɪks", "antidiuretic": "ˌæntidˌaɪjʊɹˈɛɾɪk", "sertoli": "sɚtˈoʊli", "leydig": "lˈaɪdɪɡ",
 "vaginalis": "vˌædʒɪnˈælɪs", "albuginea": "ˌælbjuːdʒˈɪniə", "rete": "ɹˈiːti", "epididymis": "ˌɛpɪdˈɪdɪmɪs",
 "cremaster": "kɹɪmˈæstɚ", "deferens": "dˈɛfɚɹɛnz", "prostaglandins": "pɹˌɑːstəɡlˈændɪnz",
 "seminalplasmin": "sˌɛmɪnəlplˈæzmɪn", "bulbourethral": "bˌʌlboʊjʊɹˈiːθɹəl", "cavernosum": "kˌævɚnˈoʊsəm",
 "spongiosum": "spˌʌndʒiˈoʊsəm", "cryptorchidism": "kɹɪptˈɔːɹkɪdˌɪzəm", "oocyte": "ˈoʊəsˌaɪt",
 "oocytes": "ˈoʊəsˌaɪts", "granulosa": "ɡɹˌænjʊlˈoʊsə", "luteum": "lˈuːtiəm", "oogenesis": "ˌoʊədʒˈɛnəsɪs",
 "myometrium": "mˌaɪoʊmˈiːtɹiəm", "endometrium": "ˌɛndoʊmˈiːtɹiəm", "perimetrium": "pˌɛɹɪmˈiːtɹiəm",
 "functionalis": "fˌʌŋkʃənˈælɪs", "basalis": "bəsˈælɪs", "uterosacral": "jˌuːɾɚɹoʊsˈeɪkɹəl", "minora": "mɪnˈɔːɹə",
 "urogenital": "jˌʊɹoʊdʒˈɛnɪɾəl", "gynecomastia": "ɡˌaɪnəkoʊmˈæstiə", "menarche": "mˈɛnɑːɹki",
 "secretory": "sˈiːkɹətˌɔːɹi", "luteal": "lˈuːtiəl", "pellucida": "pəlˈuːsɪdə", "polyspermy": "pˈɑːlispˌɜːmi",
 "gonadotropin": "ɡoʊnˌædoʊtɹˈoʊpɪn", "teratogens": "təɹˈæɾədʒɛnz", "karyotype": "kˈæɹioʊtˌaɪp",
 "karyotypes": "kˈæɹioʊtˌaɪps", "autosomes": "ˈɔːɾoʊsˌoʊmz", "homozygous": "hˌoʊmoʊzˈaɪɡəs",
 "heterozygous": "hˌɛɾɚɹoʊzˈaɪɡəs", "amenorrhea": "eɪmˌɛnəɹˈiːə",
 # --- Quiz 7 review ---
 "rubor": "ɹˈuːbɔːɹ", "calor": "kˈeɪlɔːɹ", "dolor": "dˈoʊlɔːɹ", "masseter": "məsˈiːɾɚ",
 "cardia": "kˈɑːɹdiə",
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
 "pericardium": "pair-ih-KAR-dee-um", "epicardium": "ep-ih-KAR-dee-um", "myocardium": "my-oh-KAR-dee-um",
 "endocardium": "en-doh-KAR-dee-um", "trabeculae carneae": "truh-BEK-yoo-lee KAR-nee-ee",
 "chordae tendineae": "KOR-dee ten-DIN-ee-ee", "atrioventricular": "ay-tree-oh-ven-TRIK-yoo-ler",
 "tricuspid": "try-KUS-pid", "bicuspid": "by-KUS-pid", "mitral": "MY-trul", "semilunar": "sem-ee-LOO-ner",
 "vena cava": "VEE-nuh KAY-vuh", "tamponade": "tam-puh-NAYD", "pericarditis": "pair-ih-kar-DY-tis",
 "sinoatrial": "sy-noh-AY-tree-ul", "Purkinje": "pur-KIN-jee", "autorhythmicity": "aw-toh-rith-MIS-ih-tee",
 "arrhythmia": "uh-RITH-mee-uh", "tachycardia": "tak-ih-KAR-dee-uh", "bradycardia": "brad-ih-KAR-dee-uh",
 "fibrillation": "fib-rih-LAY-shun", "systole": "SIS-tuh-lee", "diastole": "dy-AS-tuh-lee",
 "isovolumetric": "eye-soh-vol-yoo-MET-rik", "intercalated": "in-TER-kuh-lay-tid", "inotropic": "in-uh-TROH-pik",
 "natriuretic": "nay-tree-yoo-RET-ik", "baroreceptor": "bair-oh-ree-SEP-ter", "chemoreceptor": "kee-moh-ree-SEP-ter",
 "vasomotor": "vay-zoh-MOH-ter", "hypovolemic": "hy-poh-voh-LEE-mik", "orthostatic": "or-thoh-STAT-ik",
 "tunica intima": "TOO-nih-kuh IN-tih-muh", "tunica media": "TOO-nih-kuh MEE-dee-uh",
 "tunica externa": "TOO-nih-kuh ek-STER-nuh", "adventitia": "ad-ven-TISH-ee-uh", "fenestrated": "FEN-eh-stray-tid",
 "sinusoidal": "sy-nuh-SOY-dul", "arteriole": "ar-TEER-ee-ohl", "venule": "VEN-yool",
 "brachiocephalic": "bray-kee-oh-seh-FAL-ik", "subclavian": "sub-KLAY-vee-un", "jugular": "JUG-yoo-ler",
 "basilic": "buh-SIL-ik", "cephalic": "seh-FAL-ik", "azygos": "AZ-ih-gus", "celiac": "SEE-lee-ak",
 "mesenteric": "mez-en-TAIR-ik", "iliac": "IL-ee-ak", "popliteal": "pop-lih-TEE-ul", "dorsalis pedis": "dor-SAL-is PEE-dis",
 "saphenous": "suh-FEE-nus", "lymphedema": "lim-fuh-DEE-muh", "cisterna chyli": "sis-TER-nuh KY-lee",
 "Peyer's": "PY-erz", "pharyngeal": "fuh-RIN-jee-ul", "palatine": "PAL-uh-tyne", "lysozyme": "LY-suh-zyme",
 "cytotoxic": "sy-toh-TOK-sik", "humoral": "HYOO-mer-ul", "inguinal": "ING-gwih-nul", "axillary": "AK-sih-lair-ee",
 "peristalsis": "pair-ih-STAL-sis", "deglutition": "dee-gloo-TISH-un", "mastication": "mas-tih-KAY-shun",
 "alimentary": "al-ih-MEN-tuh-ree", "mucosa": "myoo-KOH-suh", "submucosa": "sub-myoo-KOH-suh",
 "muscularis": "mus-kyoo-LAIR-is", "serosa": "seh-ROH-suh", "lamina propria": "LAM-ih-nuh PROH-pree-uh",
 "peritoneum": "pair-ih-tuh-NEE-um", "orbicularis oris": "or-bik-yoo-LAIR-is OR-is", "buccinator": "BUK-sih-nay-ter",
 "uvula": "YOO-vyoo-luh", "amylase": "AM-ih-lays", "parotid": "puh-ROT-id", "submandibular": "sub-man-DIB-yoo-ler",
 "nasopharynx": "nay-zoh-FAIR-inks", "oropharynx": "or-oh-FAIR-inks", "laryngopharynx": "luh-ring-goh-FAIR-inks",
 "hiatus": "hy-AY-tus", "chyme": "kyme", "fundus": "FUN-dus", "pylorus": "py-LOR-us", "rugae": "ROO-jee",
 "pepsinogen": "pep-SIN-uh-jen", "gastrin": "GAS-trin", "cholecystokinin": "koh-luh-sis-tuh-KY-nin",
 "secretin": "sih-KREE-tin", "duodenum": "doo-uh-DEE-num", "jejunum": "jih-JOO-num", "ileum": "IL-ee-um",
 "ileocecal": "il-ee-oh-SEE-kul", "plicae circulares": "PLY-see sur-kyoo-LAIR-eez", "villi": "VIL-eye",
 "microvilli": "my-kroh-VIL-eye", "cecum": "SEE-kum", "sigmoid": "SIG-moyd", "teniae coli": "TEE-nee-ee KOH-ly",
 "haustra": "HAW-struh", "diverticulosis": "dy-ver-tik-yoo-LOH-sis", "diverticulitis": "dy-ver-tik-yoo-LY-tis",
 "emulsification": "ih-mul-sih-fih-KAY-shun", "bilirubin": "bil-ih-ROO-bin", "trypsinogen": "trip-SIN-uh-jen",
 "pancreatitis": "pan-kree-uh-TY-tis", "catabolism": "kuh-TAB-uh-liz-um", "anabolism": "uh-NAB-uh-liz-um",
 "glycolysis": "gly-KOL-ih-sis", "gluconeogenesis": "gloo-koh-nee-oh-JEN-uh-sis", "lipolysis": "lih-POL-ih-sis",
 "lipogenesis": "lip-oh-JEN-uh-sis", "hypothalamus": "hy-poh-THAL-uh-mus", "nares": "NAIR-eez",
 "conchae": "KONG-kee", "meatus": "mee-AY-tus", "paranasal": "pair-uh-NAY-zul", "ethmoid": "ETH-moyd",
 "sphenoid": "SFEE-noyd", "Eustachian": "yoo-STAY-shun", "larynx": "LAIR-inks", "epiglottis": "ep-ih-GLOT-is",
 "cricoid": "KRY-koyd", "glottis": "GLOT-is", "trachea": "TRAY-kee-uh", "carina": "kuh-RY-nuh",
 "bronchi": "BRONG-ky", "bronchiole": "BRONG-kee-ohl", "alveolus": "al-VEE-uh-lus", "alveoli": "al-VEE-uh-ly",
 "pneumocyte": "NOO-muh-site", "surfactant": "ser-FAK-tunt", "pleura": "PLOOR-uh", "hilum": "HY-lum",
 "lingula": "LING-gyoo-luh", "eupnea": "YOOP-nee-uh", "phrenic": "FREN-ik", "oxyhemoglobin": "ok-see-HEE-muh-gloh-bin",
 "sternocleidomastoid": "ster-noh-kly-doh-MAS-toyd", "scalene": "SKAY-leen",
 "retroperitoneal": "reh-troh-pair-ih-tuh-NEE-ul", "nephron": "NEF-ron", "hilum": "HY-lum",
 "calyx": "KAY-liks", "calyces": "KAL-ih-seez", "arcuate": "AR-kyoo-it", "glomerulus": "gloh-MAIR-yoo-lus",
 "peritubular": "pair-ih-TOO-byoo-ler", "convoluted": "KON-vuh-loo-tid", "Bowman's": "BOH-munz",
 "Henle": "HEN-lee", "detrusor": "dih-TROO-ser", "urethra": "yoo-REE-thruh", "ureter": "YOOR-eh-ter",
 "creatinine": "kree-AT-ih-neen", "micturition": "mik-choo-RISH-un", "juxtaglomerular": "juks-tuh-gloh-MAIR-yoo-ler",
 "macula densa": "MAK-yoo-luh DEN-suh", "renin": "REE-nin", "angiotensinogen": "an-jee-oh-ten-SIN-oh-jen",
 "angiotensin": "an-jee-oh-TEN-sin", "aldosterone": "al-DOS-ter-ohn", "vasopressin": "vay-zoh-PRES-in",
 "acidosis": "as-ih-DOH-sis", "alkalosis": "al-kuh-LOH-sis", "seminiferous": "sem-ih-NIF-er-us",
 "Sertoli": "ser-TOH-lee", "spermatogonia": "sper-mat-oh-GOH-nee-uh", "spermatocyte": "sper-MAT-oh-site",
 "spermatid": "SPER-muh-tid", "spermatozoa": "sper-mat-oh-ZOH-uh", "spermiogenesis": "sper-mee-oh-JEN-uh-sis",
 "acrosome": "AK-roh-sohm", "Leydig": "LY-dig", "tunica vaginalis": "TOO-nih-kuh vaj-ih-NAL-is",
 "tunica albuginea": "TOO-nih-kuh al-byoo-JIN-ee-uh", "rete testis": "REE-tee TES-tis", "epididymis": "ep-ih-DID-ih-mis",
 "cremaster": "krih-MAS-ter", "ductus deferens": "DUK-tus DEF-er-enz", "vas deferens": "vas DEF-er-enz",
 "bulbourethral": "bul-boh-yoo-REE-thrul", "corpus cavernosum": "KOR-pus kav-er-NOH-sum",
 "corpus spongiosum": "KOR-pus spun-jee-OH-sum", "cryptorchidism": "krip-TOR-kih-diz-um", "oocyte": "OH-uh-site",
 "granulosa": "gran-yoo-LOH-suh", "antrum": "AN-trum", "corpus luteum": "KOR-pus LOO-tee-um",
 "corpus albicans": "KOR-pus AL-bih-kanz", "oogenesis": "oh-uh-JEN-uh-sis", "infundibulum": "in-fun-DIB-yoo-lum",
 "fimbriae": "FIM-bree-ee", "perimetrium": "pair-ih-MEE-tree-um", "myometrium": "my-oh-MEE-tree-um",
 "endometrium": "en-doh-MEE-tree-um", "stratum functionalis": "STRAY-tum funk-shuh-NAL-is",
 "stratum basalis": "STRAY-tum buh-SAL-is", "perineum": "pair-ih-NEE-um", "episiotomy": "eh-pee-zee-OT-uh-mee",
 "lactiferous": "lak-TIF-er-us", "gynecomastia": "gy-nuh-koh-MAS-tee-uh", "menarche": "MEN-ar-kee",
 "amphimixis": "am-fih-MIK-sis", "capacitation": "kuh-pas-ih-TAY-shun", "corona radiata": "kuh-ROH-nuh ray-dee-AH-tuh",
 "zona pellucida": "ZOH-nuh peh-LOO-sih-duh", "zygote": "ZY-goht", "morula": "MOR-yoo-luh",
 "blastocyst": "BLAS-toh-sist", "trophoblast": "TROH-foh-blast", "parturition": "par-choo-RISH-un",
 "teratogen": "tuh-RAT-uh-jen", "diploid": "DIP-loyd", "haploid": "HAP-loyd", "karyotype": "KAIR-ee-oh-type",
 "allele": "uh-LEEL", "homozygous": "hoh-moh-ZY-gus", "heterozygous": "het-er-oh-ZY-gus", "trisomy": "TRY-soh-mee",
 "epicanthic": "ep-ih-KAN-thik", "amenorrhea": "ay-men-uh-REE-uh", "Klinefelter": "KLINE-fel-ter",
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

# Acronyms: any ALL-CAPS token of 2-5 letters (optionally plural, "CSFs") is spelled out letter by
# letter, with a space between letters so the narrator doesn't blend them ("EPO" -> E P O).
LETTER = {"A": "ˈeɪ", "B": "bˈiː", "C": "sˈiː", "D": "dˈiː", "E": "ˈiː", "F": "ˈɛf", "G": "dʒˈiː",
          "H": "ˈeɪtʃ", "I": "ˈaɪ", "J": "dʒˈeɪ", "K": "kˈeɪ", "L": "ˈɛl", "M": "ˈɛm", "N": "ˈɛn",
          "O": "ˈoʊ", "P": "pˈiː", "Q": "kjˈuː", "R": "ˈɑːɹ", "S": "ˈɛs", "T": "tˈiː", "U": "jˈuː",
          "V": "vˈiː", "W": "dˈʌbəljuː", "X": "ˈɛks", "Y": "wˈaɪ", "Z": "zˈiː"}
SAY_AS_WORD = {"SOAP", "AIDS", "COVID", "NASA", "MALT"}
_ACR = re.compile(r"(?<![A-Za-z'])([A-Z]{2,5})(\d*)('s|s)?(?![A-Za-z'])")
DIGIT = {"0": "zˈiəɹoʊ", "1": "wˈʌn", "2": "tˈuː", "3": "θɹˈiː", "4": "fˈɔːɹ", "5": "fˈaɪv",
         "6": "sˈɪks", "7": "sˈɛvən", "8": "ˈeɪt", "9": "nˈaɪn"}

def spell(acr, digits="", plural=""):
    """Letters (and any trailing digits, "MA1") spoken one by one; "'s" or "s" adds a final z."""
    out = " ".join([LETTER[c] for c in acr] + [DIGIT[d] for d in digits])
    if plural:
        out += "z"
    return out

def to_phonemes(text, phonemize):
    """Return a phoneme string with acronyms spelled out and dictionary words swapped in,
    or None if nothing needed changing."""
    pieces, pos, changed = [], 0, False
    for m in _ACR.finditer(text):
        if m.group(1) in SAY_AS_WORD:
            continue
        pieces.append(("text", text[pos:m.start()]))
        pieces.append(("ipa", spell(m.group(1), m.group(2), m.group(3))))
        pos, changed = m.end(), True
    pieces.append(("text", text[pos:]))
    out = []
    for kind, p in pieces:
        if kind == "ipa":
            out.append(p); continue
        parts = _RX.split(p)
        for i, q in enumerate(parts):
            if i % 2:
                out.append(IPA[q.lower()]); changed = True
            elif q.strip():
                out.append(phonemize(q).strip())
    return " ".join(x for x in out if x) if changed else None
