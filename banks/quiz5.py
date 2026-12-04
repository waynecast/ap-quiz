# A&P Quiz #5 question bank (Lecture 13: Muscle Tissue). Built by build.py.
# Quiz #5 was moved to Mon 12/7 and covers the Muscle Tissue lecture (per the instructor's study guide).
# Format per question: topic, q (prompt), a (correct answer), w (wrong answers), e (explanation), s (source)
# Sources cite slide POSITION in "AP - 13 Muscle Tissue.pptx". Ligaments (topic 20) also cite L5 (Tissues), slide 52;
# scar tissue (topic 2) also cites the textbook (Marieb, Ch. 3 tissue repair).

TOPICS = {
    1: "What sets muscle apart from all other tissues",
    2: "Cardiac vs. skeletal: scar tissue? voluntary or involuntary?",
    3: "Shape of cardiac muscle fibers",
    4: "Smooth vs. cardiac vs. skeletal (A)",
    5: "The 3rd (oblique) layer of smooth muscle",
    6: "What inside a skeletal fiber makes it contract (myofibrils)",
    7: "Muscle cell organelles and their 'sarco-' names",
    8: "Transverse (T) tubules",
    9: "Purpose of the sarcoplasmic reticulum",
    10: "Role of tropomyosin",
    11: "Sarcomere: the A band",
    12: "Sarcomere: the I band",
    13: "Sarcomere: the H zone (and M line)",
    14: "Which part of the sarcomere binds calcium",
    15: "Contraction: which regions get SHORTER",
    16: "Contraction: what gets longer / stays the same",
    17: "Thick vs. thin filament",
    18: "CT wrappings: endomysium, perimysium, epimysium (A)",
    19: "CT wrappings: endomysium, perimysium, epimysium (B)",
    20: "Tendon vs. ligament",
    21: "Aponeurosis",
    22: "Fascia",
    23: "Size order: myofibril, muscle fiber, fascicle",
    24: "Basic unit of muscle: the sarcomere (Z line to Z line)",
    25: "Smooth vs. cardiac vs. skeletal (B)",
}

from banks.common import Bank
B = Bank()
add = B.add

# ---------- 1. What sets muscle apart ----------
add(1, "Which characteristic sets muscle tissue apart from ALL other tissue types?", "Contractility",
    ["Excitability", "Elasticity", "Extensibility"], "Contractility = the ability to forcibly shorten. Only muscle can do it.", "L13, slide 4")
add(1, "Contractility is the ability to:", "Forcibly shorten",
    ["Be stretched", "Recoil to resting length", "Respond to a stimulus"], "Contract = forcibly shorten. This is the property unique to muscle.", "L13, slide 4")
add(1, "The ability of a muscle to recoil to its resting length after contracting or stretching is called:", "Elasticity",
    ["Contractility", "Extensibility", "Excitability"], "Elasticity = spring back to original shape. Extensibility = can be stretched.", "L13, slide 4")
add(1, "Excitability (also called irritability or responsiveness) is the ability to:", "Receive and respond to a stimulus",
    ["Forcibly shorten", "Be stretched", "Return to resting length"], "Nerve and muscle both have excitability, so it is not unique to muscle.", "L13, slide 4")
add(1, "The ability of a muscle to be stretched is called:", "Extensibility",
    ["Elasticity", "Contractility", "Excitability"], "EXTENSibility = EXTEND it (stretch). Elasticity = snap back.", "L13, slide 4")
add(1, "A muscle shortens forcefully, then springs back to its resting length. Which two properties are these, in order?", "Contractility, then elasticity",
    ["Elasticity, then contractility", "Excitability, then extensibility", "Extensibility, then excitability"], "Shorten = contractility. Return to original shape = elasticity.", "L13, slide 4")
add(1, "Which prefixes all refer to muscle?", "Myo-, sarco-, mys-",
    ["Osteo-, chondro-, myo-", "Neuro-, sarco-, derm-", "Hema-, mys-, cyto-"], "Myo- (myofibril), sarco- (sarcomere), mys- (endomysium) all mean muscle.", "L13, slide 4")
add(1, "Muscle tissue has four characteristics. Which list is correct?", "Contractility, excitability, extensibility, elasticity",
    ["Contractility, conductivity, secretion, absorption", "Excitability, avascularity, polarity, regeneration", "Elasticity, filtration, extensibility, conductivity"], "The 4 E's & C: contractility, excitability, extensibility, elasticity.", "L13, slide 4")

# ---------- 2. Cardiac vs. skeletal; scar tissue; involuntary ----------
add(2, "When cardiac muscle is damaged (for example, in a heart attack), the heart:", "Forms scar tissue; it does not regenerate",
    ["Regenerates new cardiac muscle cells", "Replaces it with smooth muscle", "Grows new skeletal muscle in its place"], "Cardiac muscle is amitotic (does NOT divide), so dead tissue is replaced by fibrous scar tissue.", "L13, slide 12; textbook Ch. 3 (tissue repair)")
add(2, "Why does the heart heal with scar tissue instead of new muscle?", "Cardiac muscle cells are amitotic (don't divide)",
    ["Cardiac muscle has no blood supply", "Cardiac muscle is multinucleated", "Cardiac muscle is non-striated"], "No mitosis = no new muscle cells. Connective (scar) tissue fills the gap.", "L13, slide 12; textbook Ch. 3 (tissue repair)")
add(2, "Which type of muscle is under voluntary (conscious) control?", "Skeletal",
    ["Cardiac", "Smooth", "Both cardiac and smooth"], "Skeletal = voluntary. Cardiac and smooth = involuntary.", "L13, slides 9, 12")
add(2, "Which muscle is involuntary?", "Cardiac",
    ["Skeletal", "Biceps brachii", "Muscles that attach to bones"], "Cardiac is involuntary (so is smooth). Skeletal is voluntary.", "L13, slide 12")
add(2, "Cardiac and skeletal muscle are alike because both are:", "Striated and amitotic",
    ["Voluntary and multinucleated", "Branched and uninucleate", "Fusiform and mitotic"], "Both have stripes and neither divides. They differ in control, shape and nuclei.", "L13, slides 9, 12")
add(2, "Which feature is found in cardiac muscle but NOT skeletal muscle?", "Intercalated discs",
    ["Striations", "Myofibrils", "Sarcomeres"], "Intercalated discs (desmosomes + gap junctions) are unique to cardiac muscle.", "L13, slide 13")
add(2, "Skeletal muscle fibers are multinucleated. Cardiac muscle cells are usually:", "Uninucleate (sometimes binucleate)",
    ["Multinucleated", "Without a nucleus", "Always binucleate"], "Cardiac: usually 1 nucleus, sometimes 2. Skeletal: many, because myoblasts fuse.", "L13, slides 9, 12")
add(2, "Which statement about cardiac vs. skeletal muscle is TRUE?", "Cardiac is involuntary; skeletal is voluntary",
    ["Cardiac is voluntary; skeletal is involuntary", "Both are voluntary", "Both can regenerate by mitosis"], "You can't consciously control your heartbeat.", "L13, slides 9, 12")
add(2, "Skeletal muscle fibers are long and cylindrical. Cardiac muscle cells are:", "Short, thick and branched",
    ["Long and cylindrical too", "Fusiform (spindle-shaped)", "Flat and scale-like"], "Cardiac: branched (Y-shaped), short and thick.", "L13, slide 12")

# ---------- 3. Shape of cardiac muscle fibers ----------
add(3, "What shape are cardiac muscle cells?", "Branched (Y-shaped)",
    ["Long and cylindrical", "Fusiform (spindle-shaped)", "Round"], "Cardiac cells branch like a Y and link end to end at intercalated discs.", "L13, slide 12")
add(3, "Cardiac muscle cells are described as:", "Short, thick and branched",
    ["Long, thin and unbranched", "Spindle-shaped with tapered ends", "Up to 12 inches long"], "Short, thick, branched (Y-shaped).", "L13, slide 12")
add(3, "Cardiac muscle's striations look less uniform than skeletal muscle's because:", "The cells branch",
    ["It has no sarcomeres", "It is fusiform", "It has many nuclei"], "Branching makes the stripe pattern less even.", "L13, slide 12")
add(3, "In a cardiac muscle slide, the dark lines where branched cells join end to end are:", "Intercalated discs",
    ["Z discs", "Gap zones", "Tendons"], "Intercalated discs connect neighboring cardiac cells.", "L13, slides 13, 15")
add(3, "A muscle cell that is branched, striated and has 1–2 nuclei is:", "Cardiac",
    ["Skeletal", "Smooth", "Multi-unit smooth"], "Branched + striated = cardiac.", "L13, slide 12")
add(3, "Intercalated discs contain which two structures?", "Desmosomes and gap junctions",
    ["Tight junctions and T-tubules", "Sarcomeres and tendons", "Myofibrils and the SR"], "Desmosomes resist mechanical stress; gap junctions let ions pass to the next cell.", "L13, slide 13")
add(3, "Which shape belongs to which muscle? (skeletal / cardiac / smooth)", "Cylindrical / branched / fusiform",
    ["Branched / cylindrical / fusiform", "Fusiform / branched / cylindrical", "Cylindrical / fusiform / branched"], "Skeletal: long cylinder. Cardiac: branched Y. Smooth: fusiform.", "L13, slides 9, 12, 16")
add(3, "The gap junctions in cardiac muscle's intercalated discs allow:", "Ions to pass between neighboring cells",
    ["The cells to divide", "Calcium to be stored", "The muscle to attach to bone"], "Communicating junctions: ions flow cell to cell, so the heart contracts as a unit.", "L13, slide 13")

# ---------- 4. Smooth vs. cardiac vs. skeletal (A) ----------
add(4, "Which muscle type is mitotic (its cells DO divide)?", "Smooth",
    ["Skeletal", "Cardiac", "Skeletal and cardiac"], "Smooth = mitotic. Skeletal and cardiac = amitotic.", "L13, slides 9, 12, 16")
add(4, "Which muscle type is NON-striated?", "Smooth",
    ["Skeletal", "Cardiac", "All three are striated"], "Smooth muscle has no stripes; that's why it is called 'smooth'.", "L13, slide 16")
add(4, "Which muscle is found ONLY in the heart?", "Cardiac",
    ["Smooth", "Skeletal", "Visceral"], "Cardiac is in the heart only.", "L13, slides 5, 12")
add(4, "Smooth muscle is found in:", "Walls of hollow organs",
    ["The heart only", "Attached to bones", "Tendons"], "Stomach, intestines, blood vessels, bladder, uterus…", "L13, slides 5, 16")
add(4, "Which muscle type is multinucleated?", "Skeletal",
    ["Cardiac", "Smooth", "All three"], "Myoblasts fuse during development to form one fiber with many nuclei.", "L13, slide 9")
add(4, "Which muscle type is the most abundant (30–40% of body mass)?", "Skeletal",
    ["Smooth", "Cardiac", "They are equal"], "Skeletal muscle attaches to bones and crosses joints.", "L13, slides 5, 8")
add(4, "Smooth muscle cells are best described as:", "Fusiform, uninucleate, non-striated, involuntary",
    ["Branched, uninucleate, striated, involuntary", "Cylindrical, multinucleated, striated, voluntary", "Fusiform, multinucleated, striated, voluntary"], "Spindle-shaped, 1 nucleus, no stripes, involuntary, mitotic.", "L13, slide 16")
add(4, "Which muscle is voluntary, striated and multinucleated?", "Skeletal",
    ["Cardiac", "Smooth", "Visceral"], "Skeletal: voluntary, long cylinders, many nuclei, striated, amitotic.", "L13, slide 9")
add(4, "Which pair of muscle types are BOTH involuntary?", "Cardiac and smooth",
    ["Skeletal and cardiac", "Skeletal and smooth", "Only skeletal"], "Only skeletal is voluntary.", "L13, slides 12, 16")

# ---------- 5. 3rd (oblique) layer of smooth muscle ----------
add(5, "Which two organs have a THIRD layer of smooth muscle?", "Stomach and uterus",
    ["Heart and lungs", "Esophagus and bladder", "Small intestine and kidney"], "Stomach and uterus add an oblique layer.", "L13, slide 18")
add(5, "What is the third layer of smooth muscle called?", "Oblique layer",
    ["Transverse layer", "Circular layer", "Longitudinal layer"], "Oblique = runs at an angle, in addition to circular and longitudinal.", "L13, slide 18")
add(5, "The oblique layer of smooth muscle runs:", "At an angle",
    ["Around the organ in rings", "Along the length of the organ", "Straight up and down through the wall"], "Oblique = slanted, at an angle.", "L13, slide 18")
add(5, "Visceral smooth muscle usually has two layers. They are:", "Inner circular and outer longitudinal",
    ["Inner longitudinal and outer circular", "Inner oblique and outer circular", "Inner circular and outer oblique"], "Circular inside, longitudinal outside; stomach and uterus add an oblique layer.", "L13, slide 18")
add(5, "The stomach has three smooth muscle layers. Which list is correct?", "Circular, longitudinal, oblique",
    ["Circular, longitudinal, transverse", "Endomysium, perimysium, epimysium", "Oblique, striated, cardiac"], "The 3rd (oblique) layer lets the stomach churn food.", "L13, slide 18")
add(5, "Which organ does NOT normally have an oblique smooth muscle layer?", "Bladder",
    ["Stomach", "Uterus", "None of these; all three have it"], "The slides list only the stomach and uterus.", "L13, slide 18")
add(5, "The layered smooth muscle with a possible oblique layer is which type?", "Visceral (single-unit) smooth muscle",
    ["Multi-unit smooth muscle", "Cardiac muscle", "Skeletal muscle"], "Visceral (single-unit) is the common type in hollow organ walls. Multi-unit is rare (iris, arrector pili).", "L13, slides 18–19")
add(5, "Why does the uterus benefit from a third (oblique) layer?", "It helps expel the baby during childbirth",
    ["It stores calcium", "It lets the uterus contract voluntarily", "It attaches the uterus to bone"], "Smooth muscle in the female reproductive system expels the baby during childbirth.", "L13, slides 17–18")

# ---------- 6. Myofibrils make the fiber contract ----------
add(6, "What inside a skeletal muscle fiber makes it contract?", "Myofibrils",
    ["Mitochondria", "Nuclei", "Endomysium"], "Myofibrils are made of contractile myofilaments (actin + myosin).", "L13, slide 23")
add(6, "Myofibrils fill about what percent of a muscle fiber?", "80%",
    ["10%", "30%", "50%"], "Long ribbon-like organelles filling 80% of the fiber.", "L13, slide 23")
add(6, "Myofibrils are made of contractile proteins called:", "Myofilaments (actin and myosin)",
    ["Collagen and elastin", "Keratin and melanin", "Fascicles"], "Myofibril = bundle of myofilaments.", "L13, slides 23, 25")
add(6, "Myofibrils are described as:", "Long, ribbon-like organelles",
    ["Round storage sacs", "Tubes from the cell membrane", "Connective tissue sheets"], "They run the length of the muscle fiber.", "L13, slide 23")
add(6, "A muscle fiber is a bundle of:", "Myofibrils",
    ["Fascicles", "Muscles", "Tendons"], "Fiber (cell) → contains myofibrils → made of myofilaments.", "L13, slide 29")
add(6, "Myofilaments within myofibrils are arranged in repeating units called:", "Sarcomeres",
    ["Fascicles", "T-tubules", "Terminal cisternae"], "Many sarcomeres in a row make up the length of a myofibril.", "L13, slides 28, 31")
add(6, "The striped look of skeletal muscle comes from:", "Overlapping thick and thin filaments in sarcomeres",
    ["Many nuclei in a row", "Intercalated discs", "Layers of fascia"], "Repeating sarcomeres inside the myofibrils make the striations.", "L13, slide 31")
add(6, "Which organelle is the contractile part of the skeletal muscle cell?", "Myofibril",
    ["Sarcolemma", "Sarcoplasm", "Terminal cisterna"], "Sarcolemma = membrane, sarcoplasm = cytoplasm, terminal cisterna = calcium sac.", "L13, slide 23")

# ---------- 7. Organelles and sarco- names ----------
add(7, "The sarcoplasmic reticulum is the muscle cell's version of the:", "Smooth endoplasmic reticulum",
    ["Golgi apparatus", "Nucleus", "Plasma membrane"], "SR = smooth ER of a muscle cell.", "L13, slide 23")
add(7, "The sarcolemma is the muscle fiber's:", "Plasma membrane",
    ["Cytoplasm", "Smooth ER", "Contractile unit"], "Lemma = husk/membrane.", "L13, slide 22")
add(7, "The sarcoplasm is the muscle fiber's:", "Cytoplasm",
    ["Plasma membrane", "Smooth ER", "Nucleus"], "Sarco- (muscle) + plasm (cytoplasm).", "L13, slide 22")
add(7, "Another name for a skeletal muscle cell is a:", "Muscle fiber",
    ["Myofibril", "Fascicle", "Sarcomere"], "Muscle fiber = one skeletal muscle cell.", "L13, slide 22")
add(7, "Match: SR / sarcolemma / sarcoplasm", "Smooth ER / plasma membrane / cytoplasm",
    ["Plasma membrane / smooth ER / cytoplasm", "Cytoplasm / plasma membrane / smooth ER", "Smooth ER / cytoplasm / plasma membrane"], "Reticulum = network (ER); lemma = membrane; plasm = cytoplasm.", "L13, slides 22–23")
add(7, "Sacs of the sarcoplasmic reticulum next to the T-tubules are called:", "Terminal cisternae",
    ["Sarcomeres", "Intercalated discs", "Myofibrils"], "Terminal cisternae are the calcium reservoirs.", "L13, slide 23")
add(7, "Which structure is the muscle cell's version of the cytoplasm?", "Sarcoplasm",
    ["Sarcolemma", "Sarcomere", "Sarcoplasmic reticulum"], "Sarcoplasm = cytoplasm.", "L13, slide 22")
add(7, "Which 'sarco-' term is NOT an organelle or cell part, but the contractile UNIT made of filaments?", "Sarcomere",
    ["Sarcolemma", "Sarcoplasm", "Sarcoplasmic reticulum"], "Sarcomere = Z disc to Z disc, the unit of contraction.", "L13, slides 22–23, 31")

# ---------- 8. T-tubules ----------
add(8, "Transverse (T) tubules are:", "Deep invaginations of the sarcolemma into the muscle fiber",
    ["Sacs of SR that store calcium", "Bundles of muscle fibers", "Thick filaments"], "The cell membrane dips deep inside the fiber, reaching the SR.", "L13, slide 22")
add(8, "T-tubules carry what into the muscle cell?", "Electrical signals (impulses)",
    ["Calcium from the blood", "ATP", "Oxygen"], "Lined with voltage-gated channels that conduct impulses deep into the fiber.", "L13, slide 22")
add(8, "T-tubules extend from the sarcolemma down to which structure?", "Sarcoplasmic reticulum",
    ["The nucleus", "The Z disc of the tendon", "The epimysium"], "They reach the SR so the impulse can trigger calcium release.", "L13, slide 22")
add(8, "T-tubules are lined with:", "Voltage-gated channels",
    ["Myosin heads", "Collagen fibers", "Calcium-binding troponin"], "Voltage-gated channels help conduct the impulse.", "L13, slide 22")
add(8, "T-tubules are part of which structure, folded inward?", "Sarcolemma (plasma membrane)",
    ["Sarcoplasmic reticulum", "Myofibril", "Endomysium"], "Invaginations of the sarcolemma.", "L13, slide 22")
add(8, "The terminal cisternae sit right next to the:", "T-tubules",
    ["Tendons", "Intercalated discs", "M line"], "Terminal cisternae = SR sacs adjacent to T-tubules.", "L13, slide 23")
add(8, "What does 'transverse' tell you about T-tubules?", "They run across (crosswise into) the fiber",
    ["They run along the length of a tendon", "They are made of actin", "They are only in cardiac muscle"], "Transverse = across. They plunge inward across the fiber.", "L13, slide 22")

# ---------- 9. Purpose of the SR ----------
add(9, "What is the purpose of the sarcoplasmic reticulum?", "Store calcium and release it on demand",
    ["Make ATP", "Conduct impulses from the nerve", "Anchor thin filaments"], "SR stores Ca2+ and releases it when the muscle is stimulated.", "L13, slide 23")
add(9, "Which ion does the sarcoplasmic reticulum store?", "Calcium",
    ["Sodium", "Potassium", "Chloride"], "Calcium triggers contraction by binding troponin.", "L13, slide 23")
add(9, "The slide compares the SR to:", "A membrane netting around other organelles",
    ["A cardboard box around straws", "A zipper", "A battery"], "SR = netting around the myofibrils.", "L13, slide 23")
add(9, "The calcium reservoirs of the SR are called:", "Terminal cisternae",
    ["T-tubules", "H zones", "Gap junctions"], "SR sacs next to T-tubules.", "L13, slide 23")
add(9, "If the SR did not release calcium, the muscle would:", "Not contract",
    ["Contract nonstop", "Grow new fibers", "Become striated"], "Sliding continues only as long as calcium is present.", "L13, slides 23, 37")
add(9, "Where is the calcium that triggers skeletal muscle contraction stored?", "Sarcoplasmic reticulum",
    ["Sarcolemma", "Nucleus", "Endomysium"], "SR (especially the terminal cisternae).", "L13, slide 23")
add(9, "The sarcoplasmic reticulum is which organelle, adapted for muscle?", "Smooth ER",
    ["Rough ER", "Mitochondrion", "Lysosome"], "In other cells, smooth ER also stores calcium.", "L13, slide 23")

# ---------- 10. Role of tropomyosin ----------
add(10, "What is the role of tropomyosin?", "It covers the myosin-binding sites on actin",
    ["It binds calcium", "It stores calcium", "It forms the thick filament"], "At rest, tropomyosin blocks the sites so myosin can't attach.", "L13, slide 27")
add(10, "Tropomyosin is described as:", "A short, thin, twisted filament",
    ["A ball-like protein", "A thick filament with heads", "A membrane netting"], "Tropomyosin = twisted strand. Troponin = ball-like.", "L13, slide 27")
add(10, "Tropomyosin and troponin are called:", "Regulatory proteins",
    ["Contractile myofilaments", "Connective tissue fibers", "Hormones"], "They control when myosin can bind actin.", "L13, slides 26–27")
add(10, "Tropomyosin is part of which filament?", "Thin filament (actin)",
    ["Thick filament (myosin)", "The Z disc", "The sarcolemma"], "Actin (thin) filament = actin + tropomyosin + troponin.", "L13, slide 26")
add(10, "Troponin is attached to which protein?", "Tropomyosin",
    ["Myosin", "Collagen", "Titin"], "Troponin balls sit on the tropomyosin strand.", "L13, slide 27")
add(10, "At rest, myosin heads can't grab actin because:", "Tropomyosin blocks the myosin-binding sites",
    ["Troponin is missing", "ATP blocks the heads", "The Z discs are too far apart"], "Calcium must bind troponin to move tropomyosin off the sites.", "L13, slide 27")
add(10, "When calcium binds troponin, tropomyosin:", "Moves aside and exposes the myosin-binding sites",
    ["Binds the calcium too", "Breaks into pieces", "Attaches to the Z disc"], "Then myosin heads attach to actin and pull.", "L13, slides 26–27")
add(10, "Which protein is the 'cover' and which is the 'calcium switch'?", "Tropomyosin covers; troponin binds calcium",
    ["Troponin covers; tropomyosin binds calcium", "Myosin covers; actin binds calcium", "Actin covers; myosin binds calcium"], "Tropomyosin = cover. Troponin = calcium binding site.", "L13, slide 27")

# ---------- 11. A band ----------
add(11, "The A band contains:", "The full length of the thick filament plus overlapping thin filament",
    ["Only thin filament", "Only thick filament", "Only the Z disc"], "A band = whole thick filament (myosin) plus any overlapping actin.", "L13, slide 33")
add(11, "Which band is the DARK band?", "A band",
    ["I band", "Z disc", "H zone"], "A = dArk. I = lIght.", "L13, slide 33")
add(11, "Which band does NOT change length during contraction?", "A band",
    ["I band", "H zone", "The whole sarcomere"], "The thick filament doesn't shorten, so the A band stays the same.", "L13, slide 33")
add(11, "The A band is defined by the length of which filament?", "Myosin (thick)",
    ["Actin (thin)", "Tropomyosin", "Collagen"], "It runs the entire length of the thick filament.", "L13, slide 33")
add(11, "Which proteins are found in the A band?", "Myosin and actin",
    ["Actin only", "Myosin only", "Collagen and elastin"], "Thick (myosin) for its full length, plus overlapping thin (actin).", "L13, slide 33")
add(11, "The H zone and M line are found in the center of which band?", "A band",
    ["I band", "Z disc", "Endomysium"], "H zone = central part of the A band; M line = center of H zone.", "L13, slide 35")
add(11, "Memory trick for the A band:", "A = dArk, and it stays the sAme",
    ["A = Actin only", "A = disAppears", "A = Anchors thin filaments"], "Dark, and does not change length.", "L13, slide 33")

# ---------- 12. I band ----------
add(12, "The I band contains:", "Only thin filament (actin)",
    ["Only thick filament", "Thick and thin overlapping", "Only the M line"], "I band = end regions with ONLY thin filament.", "L13, slide 33")
add(12, "Which band is the LIGHT band?", "I band",
    ["A band", "M line", "Dark band"], "I = lIght.", "L13, slide 33")
add(12, "At maximum contraction, which band disappears?", "I band",
    ["A band", "Z disc", "M line"], "The I band (and H zone) disappear as thin filaments slide in.", "L13, slide 33")
add(12, "The I band sits on both sides of which line?", "Z disc",
    ["M line", "H zone", "A band center"], "Each I band straddles a Z disc, half in each sarcomere.", "L13, slides 33–34")
add(12, "Which protein is found in the I band?", "Actin",
    ["Myosin", "Myosin and actin", "Collagen"], "Thin filament only.", "L13, slide 33")
add(12, "Memory trick for the I band:", "I = lIght, thIn only",
    ["I = Inside the H zone", "I = Includes myosin", "I = Immovable"], "Light band, thin filament only.", "L13, slide 33")
add(12, "Where in the sarcomere are the I bands?", "At the end regions",
    ["In the exact center", "Only around the M line", "Outside the muscle fiber"], "The ends, next to the Z discs.", "L13, slide 33")

# ---------- 13. H zone and M line ----------
add(13, "The H zone contains:", "Only thick filament (myosin)",
    ["Only thin filament", "Thick and thin overlapping", "Only Z discs"], "H zone = center of the A band where thin filaments don't reach.", "L13, slide 35")
add(13, "Where is the H zone?", "The center of the A band",
    ["The end of the sarcomere", "Inside the I band", "Around the Z disc"], "Most central portion of the A band.", "L13, slide 35")
add(13, "What happens to the H zone at maximum contraction?", "It disappears",
    ["It gets longer", "It stays the same", "It becomes the I band"], "Thin filaments slide in and fill it.", "L13, slide 35")
add(13, "The M line:", "Anchors thick filaments and keeps them aligned",
    ["Anchors thin filaments", "Binds calcium", "Marks the end of the sarcomere"], "M line = center of the H zone; holds the myosin in line.", "L13, slide 35")
add(13, "Which protein is in the H zone?", "Myosin",
    ["Actin", "Actin and myosin", "Troponin only"], "Thick filament only.", "L13, slide 35")
add(13, "From the center of a sarcomere outward, the order is:", "M line → H zone → rest of A band → I band → Z disc",
    ["Z disc → I band → A band → H zone → M line", "H zone → M line → I band → A band → Z disc", "M line → I band → H zone → Z disc → A band"], "Center (M) out to the end (Z).", "L13, slides 33, 35")
add(13, "Which region of the sarcomere has myosin but NO actin?", "H zone",
    ["I band", "Z disc", "Overlap zone of the A band"], "H zone = thick only. I band = thin only.", "L13, slide 35")

# ---------- 14. Which part binds calcium ----------
add(14, "Which part of the sarcomere binds calcium?", "Troponin",
    ["Tropomyosin", "Myosin", "Z disc"], "Troponin has the binding site for calcium ions.", "L13, slide 27")
add(14, "Troponin is shaped like a:", "Ball",
    ["Twisted strand", "Golf club", "Zig-zag line"], "Ball-like, attached to tropomyosin.", "L13, slide 27")
add(14, "The calcium-binding protein is part of which filament?", "Thin filament (actin)",
    ["Thick filament (myosin)", "M line", "Sarcolemma"], "Thin filament = actin + tropomyosin + troponin.", "L13, slides 26–27")
add(14, "Calcium released from the SR binds to:", "Troponin",
    ["Tropomyosin", "The myosin tail", "Actin's myosin-binding site"], "Ca2+ → troponin → tropomyosin moves → sites exposed.", "L13, slides 23, 27")
add(14, "Which protein has a binding site for CALCIUM (not for myosin)?", "Troponin",
    ["Actin", "Tropomyosin", "Collagen"], "Actin has the myosin-binding sites; troponin has the calcium-binding site.", "L13, slides 26–27")
add(14, "Myosin heads contain a binding site for:", "Actin",
    ["Calcium", "Tropomyosin", "Collagen"], "Myosin heads bind actin; troponin binds calcium.", "L13, slide 28")
add(14, "Sliding of the filaments continues as long as ___ is present.", "Calcium (with ATP for energy)",
    ["Sodium", "Glucose", "Collagen"], "ATP provides the energy; sliding continues as long as calcium is present.", "L13, slide 37")

# ---------- 15. What gets shorter ----------
add(15, "As a muscle contracts, which regions get SHORTER?", "I band and H zone",
    ["A band and I band", "A band only", "A band and M line"], "I band and H zone shrink (and disappear at max contraction). A band stays the same.", "L13, slides 33, 35")
add(15, "During contraction, the distance between Z discs:", "Shortens",
    ["Lengthens", "Stays the same", "Disappears"], "Thin filaments are pulled toward the center, dragging the Z discs closer.", "L13, slide 37")
add(15, "Which of these shortens during contraction?", "The sarcomere",
    ["The A band", "The thick filament", "The thin filament"], "The sarcomere shortens; the filaments themselves don't change length; they slide.", "L13, slide 37")
add(15, "Why does the I band shorten during contraction?", "Thin filaments slide toward the center over the thick filaments",
    ["Actin filaments shrink", "Myosin filaments shrink", "Calcium dissolves the I band"], "Sliding filament theory: filaments slide, they don't shrink.", "L13, slide 37")
add(15, "Which TWO regions disappear at maximum contraction?", "I band and H zone",
    ["A band and Z disc", "M line and A band", "Z disc and M line"], "Both are the 'only one kind of filament' zones.", "L13, slides 33, 35")
add(15, "During contraction, thin filaments are pulled toward the:", "Center of the sarcomere (M line)",
    ["Z discs", "Sarcolemma", "Tendon"], "Myosin 'walks' along actin, pulling it toward the center.", "L13, slide 37")
add(15, "The H zone gets shorter during contraction because:", "Thin filaments slide into it from both sides",
    ["Myosin filaments get shorter", "The M line disappears", "The A band gets longer"], "The thin filaments overlap more of the thick filaments.", "L13, slides 35, 37")

# ---------- 16. What gets longer / stays the same ----------
add(16, "As a muscle contracts, which band stays the SAME length?", "A band",
    ["I band", "H zone", "Sarcomere"], "The A band is the length of the thick filament, which doesn't change.", "L13, slide 33")
add(16, "As a muscle contracts, which sarcomere band gets LONGER?", "None; the A band stays the same and the I band and H zone shorten",
    ["The I band", "The H zone", "The A band"], "No band lengthens. What increases is the OVERLAP of thick and thin filaments.", "L13, slides 33, 35, 37")
add(16, "During contraction, what increases?", "The overlap between thick and thin filaments",
    ["The length of the thick filament", "The length of the I band", "The width of the H zone"], "Filaments slide past each other, overlapping more.", "L13, slide 37")
add(16, "During contraction, the length of each thin (actin) filament:", "Stays the same",
    ["Shortens", "Lengthens", "Doubles"], "Filaments slide; they don't change length.", "L13, slide 37")
add(16, "During contraction, the length of each thick (myosin) filament:", "Stays the same",
    ["Shortens", "Lengthens", "Disappears"], "That's why the A band (thick filament length) stays the same.", "L13, slides 33, 37")
add(16, "Which statement about a contracting sarcomere is correct?", "A band stays the same; I band and H zone shorten",
    ["A band shortens; I band stays the same", "All bands lengthen", "H zone lengthens; A band shortens"], "Key exam fact.", "L13, slides 33, 35")
add(16, "When a contracted muscle RELAXES (is stretched back), which regions get longer again?", "I band and H zone",
    ["A band only", "The thick filament", "The Z disc"], "The reverse of contraction: thin filaments slide back out.", "L13, slides 33, 35, 37")

# ---------- 17. Thick vs. thin ----------
add(17, "Which myofilament is the THICK filament?", "Myosin",
    ["Actin", "Tropomyosin", "Troponin"], "Myosin = thick (has heads and a tail).", "L13, slides 25, 28")
add(17, "Which myofilament is the THIN filament?", "Actin",
    ["Myosin", "Collagen", "Titin"], "Actin = thin, with tropomyosin and troponin.", "L13, slides 25–26")
add(17, "The thin filament is made of which three proteins?", "Actin, tropomyosin, troponin",
    ["Myosin, actin, collagen", "Myosin, troponin, keratin", "Actin, myosin, elastin"], "Actin plus its two regulatory proteins.", "L13, slide 26")
add(17, "Myosin has two strands, each with:", "2 heads and 1 tail",
    ["1 head and 2 tails", "A calcium-binding ball", "A twisted cover strand"], "Heads point to the sides of the sarcomere; tail points to the center.", "L13, slide 28")
add(17, "Myosin heads point toward the ___ of the sarcomere; the tails point toward the ___.", "Sides; center",
    ["Center; sides", "Z disc; Z disc", "M line; sarcolemma"], "Heads face outward toward the Z discs, tails toward the M line.", "L13, slide 28")
add(17, "Which filament contains the myosin-binding sites?", "Actin (thin)",
    ["Myosin (thick)", "Tropomyosin only", "The M line"], "Myosin heads attach to binding sites on actin.", "L13, slide 26")
add(17, "Which filament has the 'heads' that form cross bridges?", "Myosin (thick)",
    ["Actin (thin)", "Troponin", "Tropomyosin"], "Myosin heads 'walk' along actin using ATP.", "L13, slides 28, 37")
add(17, "Thin filaments are anchored at the ___; thick filaments are anchored at the ___.", "Z disc; M line",
    ["M line; Z disc", "H zone; I band", "Sarcolemma; SR"], "Z discs anchor actin; M line anchors myosin.", "L13, slides 33, 35")

# ---------- 18. CT wrappings (A): which surrounds what ----------
add(18, "Which connective tissue wrapping surrounds a SINGLE muscle fiber?", "Endomysium",
    ["Perimysium", "Epimysium", "Fascia"], "Endo- = within.", "L13, slide 41")
add(18, "Which wrapping surrounds a FASCICLE (bundle of fibers)?", "Perimysium",
    ["Endomysium", "Epimysium", "Aponeurosis"], "Peri- = around (around the bundle).", "L13, slide 43")
add(18, "Which wrapping surrounds the WHOLE muscle?", "Epimysium",
    ["Perimysium", "Endomysium", "Sarcolemma"], "Epi- = on top of.", "L13, slide 45")
add(18, "From innermost to outermost, the CT wrappings of skeletal muscle are:", "Endomysium → perimysium → epimysium",
    ["Epimysium → perimysium → endomysium", "Perimysium → endomysium → epimysium", "Endomysium → epimysium → perimysium"], "Endo (fiber) → peri (fascicle) → epi (whole muscle).", "L13, slides 40–46")
add(18, "Endomysium is like:", "Paper wrapping a single straw",
    ["A cardboard box around a bunch of straws", "A big box holding many boxes", "The tape on the shipping box"], "Speaker notes: endo = paper around one straw.", "L13, slide 41 (notes)")
add(18, "Perimysium is like:", "A cardboard box around a bunch of straws",
    ["Paper around a single straw", "A big shipping box of boxes", "A string tied to a straw"], "Speaker notes: peri = box of straws (a fascicle).", "L13, slide 43 (notes)")
add(18, "Epimysium is like:", "A big box to ship the individual boxes",
    ["Paper around one straw", "A cardboard box of straws", "A single straw"], "Speaker notes: epi = shipping box of boxes (the whole muscle).", "L13, slide 45 (notes)")
add(18, "What do the prefixes endo-, peri-, epi- mean?", "Within, around, on top of",
    ["On top of, within, around", "Around, within, on top of", "Within, on top of, around"], "Endo = within; peri = around; epi = on top of.", "L13, slides 41, 43, 45")

# ---------- 19. CT wrappings (B): tissue type, function ----------
add(19, "Endomysium is made of which connective tissue?", "Areolar CT",
    ["Dense irregular CT", "Dense regular CT", "Hyaline cartilage"], "Endomysium = areolar. Peri and epi = dense irregular.", "L13, slide 41")
add(19, "Perimysium and epimysium are made of:", "Dense irregular CT",
    ["Areolar CT", "Dense regular CT", "Adipose tissue"], "Both dense irregular.", "L13, slides 43, 45")
add(19, "Which wrapping electrically insulates every muscle fiber?", "Endomysium",
    ["Perimysium", "Epimysium", "Fascia"], "Endomysium insulates each fiber.", "L13, slide 41")
add(19, "Which wrapping protects and supports each BUNDLE of muscle fibers?", "Perimysium",
    ["Endomysium", "Epimysium", "Sarcolemma"], "Perimysium wraps the fascicle.", "L13, slide 43")
add(19, "Which wrapping protects and supports the ENTIRE skeletal muscle?", "Epimysium",
    ["Endomysium", "Perimysium", "Myofibril"], "Epimysium wraps the whole muscle.", "L13, slide 45")
add(19, "Which muscle type has all three CT wrapping layers?", "Skeletal only",
    ["Cardiac only", "Smooth only", "All three muscle types"], "Cardiac and smooth muscle do NOT have all three layers.", "L13, slide 40")
add(19, "Which is NOT a function of connective tissue in muscle?", "Storing calcium for contraction",
    ["Protection and support", "Attaching muscle to bone", "Distributing blood vessels and nerves"], "Calcium storage is the SR's job.", "L13, slide 40")
add(19, "A fascicle is wrapped in perimysium. The individual fibers inside it are each wrapped in:", "Endomysium",
    ["Epimysium", "Fascia", "Another perimysium"], "Each fiber has its own endomysium.", "L13, slides 41–44")

# ---------- 20. Tendon vs. ligament ----------
add(20, "A tendon connects:", "Muscle to bone",
    ["Bone to bone", "Muscle to skin", "Bone to cartilage only"], "Tendon = thick cord, muscle to bone.", "L13, slide 47")
add(20, "A ligament connects:", "Bone to bone",
    ["Muscle to bone", "Muscle to muscle", "Skin to muscle"], "Ligaments hold bones together at joints.", "L13, slide 47; L5, slide 52")
add(20, "Tendons are made of which tissue?", "Dense regular CT",
    ["Dense irregular CT", "Areolar CT", "Elastic cartilage"], "Parallel collagen fibers: strong in one direction.", "L13, slide 47")
add(20, "Tendons and ligaments are both made of:", "Dense regular connective tissue",
    ["Smooth muscle", "Areolar connective tissue", "Hyaline cartilage"], "Dense regular CT is found in tendons and ligaments.", "L13, slide 47; L5, slide 52")
add(20, "A tendon is described as a:", "Thick, cord-like structure",
    ["Thin, broad, flat sheet", "Layer external to the epimysium", "Membrane netting"], "Cord = tendon. Sheet = aponeurosis.", "L13, slide 47")
add(20, "The Achilles (calcaneal) tendon attaches the calf muscles to the calcaneus. This is an example of:", "Muscle to bone (tendon)",
    ["Bone to bone (ligament)", "Muscle to muscle (aponeurosis)", "Separating muscles (fascia)"], "Tendons always join muscle to bone.", "L13, slide 47")
add(20, "The ACL connects the femur to the tibia. That makes it a:", "Ligament",
    ["Tendon", "Aponeurosis", "Fascia"], "Bone to bone = ligament.", "L13, slide 47; L5, slide 52")
add(20, "Memory trick: tendons and ligaments", "Tendon = muscle-to-bone (T for 'tie muscle'); Ligament = bone-to-bone",
    ["Tendon = bone-to-bone; Ligament = muscle-to-bone", "Both connect muscle to muscle", "Both are sheets of fascia"], "MTB: Muscle-Tendon-Bone. BLB: Bone-Ligament-Bone.", "L13, slide 47; L5, slide 52")

# ---------- 21. Aponeurosis ----------
add(21, "An aponeurosis is a:", "Thin, broad, flat sheet",
    ["Thick, cord-like structure", "Wrapping around a single fiber", "Membrane netting in the cell"], "A flat sheet version of a tendon.", "L13, slide 47")
add(21, "An aponeurosis connects:", "Muscle to muscle, or muscle to bone",
    ["Bone to bone only", "Skin to bone only", "Nerve to muscle"], "Thin broad sheet; muscle to muscle or muscle to bone.", "L13, slide 47")
add(21, "An aponeurosis is made of:", "Dense regular CT",
    ["Areolar CT", "Dense irregular CT", "Fibrocartilage"], "Same tissue as a tendon.", "L13, slide 47")
add(21, "How does an aponeurosis differ from a tendon?", "It is a flat sheet instead of a cord",
    ["It connects bone to bone", "It is made of smooth muscle", "It surrounds a single fiber"], "Tendon = cord; aponeurosis = sheet.", "L13, slide 47")
add(21, "Which structure could connect one muscle to ANOTHER muscle?", "Aponeurosis",
    ["Ligament", "Endomysium", "T-tubule"], "Aponeurosis: muscle to muscle or muscle to bone.", "L13, slide 47")
add(21, "Aponeuroses, tendons and fascia form because:", "The CT wrappings extend past the muscle fibers",
    ["Muscle fibers turn into bone", "The SR grows outward", "Ligaments split apart"], "The CT wrappings collectively extend past the fibers.", "L13, slides 47–48")
add(21, "Tendon, aponeurosis and fascia are grouped as:", "CT accessory structures",
    ["Myofilaments", "Regulatory proteins", "Sarcomere bands"], "CT accessory structures of skeletal muscle.", "L13, slides 39, 47–48")

# ---------- 22. Fascia ----------
add(22, "Fascia is located:", "External to the epimysium",
    ["Inside each muscle fiber", "Around a single fascicle", "Between Z discs"], "Fascia lies outside the epimysium.", "L13, slide 48")
add(22, "Which is a function of fascia?", "Separates individual muscles and binds muscles of similar function",
    ["Connects bone to bone", "Stores calcium", "Electrically insulates each fiber"], "Two functions: separate muscles, bind similar muscles together.", "L13, slide 48")
add(22, "Fascia is made of:", "Dense regular CT",
    ["Areolar CT", "Dense irregular CT", "Smooth muscle"], "Dense regular CT (per the slide).", "L13, slide 48")
add(22, "Which structure binds together muscles of similar function?", "Fascia",
    ["Ligament", "Endomysium", "Tendon"], "Fascia separates muscles and groups similar ones.", "L13, slide 48")
add(22, "Which structure separates individual muscles from one another?", "Fascia",
    ["Aponeurosis", "Endomysium", "Sarcolemma"], "Fascia, outside the epimysium.", "L13, slide 48")
add(22, "Match: tendon / ligament / aponeurosis / fascia", "Muscle–bone cord / bone–bone / flat sheet / outside epimysium, separates muscles",
    ["Bone–bone / muscle–bone cord / outside epimysium / flat sheet", "Flat sheet / bone–bone / muscle–bone cord / outside epimysium", "Outside epimysium / flat sheet / bone–bone / muscle–bone cord"], "The four are often tested together.", "L13, slides 47–48; L5, slide 52")
add(22, "Going from the muscle outward, which order is correct?", "Epimysium, then fascia",
    ["Fascia, then epimysium", "Fascia, then perimysium", "Endomysium, then fascia, then perimysium"], "Fascia is external to the epimysium.", "L13, slide 48")

# ---------- 23. Size order ----------
add(23, "Put these in order from SMALLEST to LARGEST:", "Myofibril → muscle fiber → fascicle",
    ["Fascicle → muscle fiber → myofibril", "Muscle fiber → myofibril → fascicle", "Myofibril → fascicle → muscle fiber"], "Myofibrils fill a fiber; many fibers make a fascicle.", "L13, slides 29, 43")
add(23, "Put these in order from LARGEST to SMALLEST:", "Muscle → fascicle → muscle fiber → myofibril → myofilament",
    ["Muscle → muscle fiber → fascicle → myofilament → myofibril", "Fascicle → muscle → myofibril → fiber → myofilament", "Myofilament → myofibril → fiber → fascicle → muscle"], "A muscle is a bundle of bundles (fascicles) of fibers.", "L13, slides 29, 43")
add(23, "A fascicle is a bundle of:", "Muscle fibers",
    ["Myofibrils", "Muscles", "Myofilaments"], "Fascicle = bundle of muscle fibers, wrapped in perimysium.", "L13, slide 43")
add(23, "Which is the LARGEST of these?", "Fascicle",
    ["Muscle fiber", "Myofibril", "Myofilament"], "Fascicle > fiber > myofibril > myofilament.", "L13, slides 29, 43")
add(23, "Which is the SMALLEST of these?", "Myofilament",
    ["Myofibril", "Muscle fiber", "Fascicle"], "Actin and myosin are the smallest pieces listed.", "L13, slide 29")
add(23, "The slide's recap: Myofilaments → ___ → muscle fibers → muscle tissue.", "Myofibrils",
    ["Fascicles", "Sarcomeres", "Tendons"], "Myofilaments (actin + myosin) → myofibrils → muscle fibers → muscle tissue.", "L13, slide 29")
add(23, "A skeletal muscle is described as:", "A bundle of bundles of muscle fibers",
    ["A single long cell", "A bundle of myofilaments only", "A sheet of fascia"], "The 'bundles' are fascicles.", "L13, slide 29")

# ---------- 24. Sarcomere: basic unit ----------
add(24, "What is the basic structural and functional unit of skeletal muscle?", "Sarcomere",
    ["Myofibril", "Fascicle", "Muscle fiber"], "Sarcomere = smallest part of a muscle that can contract.", "L13, slide 31")
add(24, "A sarcomere runs from:", "One Z line to the next Z line",
    ["One M line to the next M line", "One H zone to the next", "The tendon to the bone"], "Z disc to Z disc.", "L13, slides 32–33")
add(24, "The smallest part of a muscle that can contract is the:", "Sarcomere",
    ["Myofilament", "Myofibril", "Muscle fiber"], "Myofilaments can't contract alone; they slide within a sarcomere.", "L13, slide 31")
add(24, "Z discs (lines) are:", "Zig-zag lines at the ends of a sarcomere that anchor thin filaments",
    ["The center of the sarcomere that anchors thick filaments", "Bands with only thick filament", "Calcium storage sacs"], "Z = end; anchors actin.", "L13, slide 33")
add(24, "Sarcomeres are arranged:", "In repeating units along the length of a myofibril",
    ["Randomly inside the sarcoplasm", "Only at the ends of the muscle", "Outside the sarcolemma"], "Many successive sarcomeres make up a myofibril.", "L13, slides 28, 31")
add(24, "Sliding filament theory says the sarcomere shortens because:", "Myosin heads use ATP to 'walk' along actin, pulling it toward the center",
    ["Actin filaments shrink", "Calcium pulls the Z discs together directly", "The tendon pulls on the sarcomere"], "Cross bridges pull thin filaments toward the M line.", "L13, slide 37")
add(24, "What provides the energy for the filaments to slide?", "ATP",
    ["Calcium", "Glucose directly", "Oxygen directly"], "ATP is the energy; calcium is the trigger.", "L13, slide 37")

# ---------- 25. Smooth vs. cardiac vs. skeletal (B) ----------
add(25, "Which muscle is involuntary, striated and branched?", "Cardiac",
    ["Skeletal", "Smooth", "Multi-unit smooth"], "Branched + striated + involuntary = cardiac.", "L13, slide 12")
add(25, "Which muscle is involuntary, non-striated and fusiform?", "Smooth",
    ["Cardiac", "Skeletal", "None of these"], "Smooth muscle: wide middle, tapered ends.", "L13, slide 16")
add(25, "Multi-unit smooth muscle is found in:", "The iris of the eye and arrector pili muscles",
    ["The stomach and uterus", "The heart", "The biceps brachii"], "Multi-unit is rare and has no gap junctions.", "L13, slide 19")
add(25, "Which muscle type attaches to bones and crosses joints?", "Skeletal",
    ["Cardiac", "Smooth", "Visceral"], "Skeletal muscle moves bones.", "L13, slide 8")
add(25, "Which is a function of SKELETAL muscle?", "Generating heat",
    ["Moving food along the GI tract", "Pumping blood through the heart", "Moving urine from kidney to bladder"], "Skeletal: movement, posture, stabilize joints, generate heat, sphincters.", "L13, slide 10")
add(25, "Moving food along the GI tract is a function of which muscle?", "Smooth",
    ["Skeletal", "Cardiac", "All three"], "Smooth muscle's job depends on its location.", "L13, slide 17")
add(25, "Which muscle can be up to 12 inches long?", "Skeletal",
    ["Cardiac", "Smooth", "Multi-unit smooth"], "Long cylindrical fibers, 12 inches or longer.", "L13, slide 9")
add(25, "When a skeletal muscle contracts, the insertion moves toward the:", "Origin",
    ["Insertion", "Belly", "Fascia"], "Origin = doesn't move (usually proximal). Insertion = moves (usually distal).", "L13, slide 8")
add(25, "Which muscle type is uninucleate, mitotic, and found in hollow organ walls?", "Smooth",
    ["Cardiac", "Skeletal", "None"], "Smooth is the only mitotic muscle.", "L13, slide 16")

QUIZ = {"id": "q5", "title": "A&P Quiz #5", "lectures": "Lecture 13",
        "units": {"L13": "Muscle Tissue"},
        "topics": TOPICS, "questions": B.Q}
