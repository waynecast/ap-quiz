# Builds questions.json for the A&P practice app from every bank in banks/.
# To add a quiz: create banks/quizN.py (copy quiz2.py's layout) and banks/cards_qN.py, then add both below.
import json, re
from collections import Counter
from banks import quiz1, quiz2, quiz3, quiz4, quiz5, quiz6, quiz7, midterm, cards_q1, cards_q2, cards_q3, cards_q4, cards_q5, cards_q6, cards_q7

QUIZZES = [(quiz1.QUIZ, cards_q1.CARDS), (quiz2.QUIZ, cards_q2.CARDS), (quiz3.QUIZ, cards_q3.CARDS), (quiz4.QUIZ, cards_q4.CARDS), (midterm.QUIZ, []), (quiz5.QUIZ, cards_q5.CARDS), (quiz6.QUIZ, cards_q6.CARDS), (quiz7.QUIZ, cards_q7.CARDS)]

def diagram_cards(key, topic, img, label):
    tag = lambda n: f"#{n}" if isinstance(n, int) else n
    return [(topic, f"{label} {tag(n)}", name, src, img, tag(n), hint)
            for n, (name, hint, src) in key.items()]

EXTRA = {"q3": diagram_cards(quiz3.SKULL, 12, "img/skull.jpg", "Skull handout")
             + diagram_cards(quiz3.SPINE, 19, "img/spine.jpg", "Spine handout"),
         "q4": diagram_cards(quiz4.SCAPULA, 1, "img/scapula.jpg", "Scapula handout")
             + diagram_cards(quiz4.GIRDLE, 2, "img/girdle.jpg", "Pectoral girdle handout")
             + diagram_cards(quiz4.PELVIS, 9, "img/pelvis.jpg", "Pelvis handout")
             + diagram_cards(quiz4.HUMERUS, 11, "img/humerus.jpg", "Humerus handout")
             + diagram_cards(quiz4.FEMUR, 12, "img/femur.jpg", "Femur handout")
             + diagram_cards(quiz4.FOREARM, 15, "img/forearm.jpg", "Forearm handout")
             + diagram_cards(quiz4.LEG, 16, "img/leg.jpg", "Leg handout")
             + diagram_cards(quiz4.HAND, 21, "img/hand.jpg", "Hand handout")
             + diagram_cards(quiz4.FOOT, 22, "img/foot.jpg", "Foot handout")}

def unit(qz, s):
    m = re.match(r"(L\d+)", s)
    # "src_units": decks a quiz cites for sources but doesn't list as its own lectures (no unit button).
    assert m and (m.group(1) in qz["units"] or m.group(1) in qz.get("src_units", ())), (qz["id"], s)
    return m.group(1)

out = {"title": "A&P Practice", "quizzes": []}
for qz, cards in QUIZZES:
    c = Counter(q["topic"] for q in qz["questions"])
    for t in qz["topics"]:
        assert c[t] >= 5, (qz["id"], t, c[t])
    for q in qz["questions"]:
        q["u"] = unit(qz, q["s"])
    deck = []
    for t, f, b, s in cards:
        assert t in qz["topics"], (qz["id"], t, f)
        deck.append({"topic": t, "f": f, "b": b, "s": s, "u": unit(qz, s)})
    # Diagram cards: front shows the image + number; reversed, it shows the image + structure name.
    for t, f, name, s, img, num, hint in EXTRA.get(qz["id"], []):
        deck.append({"topic": t, "f": f, "b": name, "n": hint, "s": s, "u": unit(qz, s), "img": img,
                     "rf": f"Find the {name[0].lower() + name[1:]}", "rb": num})
    fronts = Counter(d["f"] for d in deck)
    assert all(v == 1 for v in fronts.values()), [k for k, v in fronts.items() if v > 1]
    ct = Counter(d["topic"] for d in deck)
    names = {}
    for t in qz["topics"]:
        names.setdefault(qz["topics"][t], 0)
        names[qz["topics"][t]] += ct[t]
    assert not deck or all(v >= 2 for v in names.values()), names
    for g in qz.get("dgNames", {}):
        assert sum(q.get("dg") == g for q in qz["questions"]) >= 10, g
    qz["cards"] = deck
    out["quizzes"].append(qz)
    print(qz["id"], len(qz["questions"]), "questions,", len(deck), "cards")
json.dump(out, open("questions.json", "w"), ensure_ascii=False, indent=1)
