# A&P Quiz #7 question bank (Lectures 22-25: Lymphatic & Immune, Digestive I & II, vitamins from Nutrition). Built by build.py.
# Topics follow the instructor's 25 review hints (Quiz #7, Tue 12/22/2026).
# Format per question: topic, q (prompt), a (correct answer), w (wrong answers), e (explanation), s (source)
# Sources cite slide POSITION in the deck. L22 = Lymphatic & Immune, L23 = Digestive I, L24 = Digestive II,
# L25 = Nutrition, Metabolism & Body Temp.
from banks.common import Bank
from banks.guide_q7 import GUIDE

TOPICS = {
    1: "Two jobs of the lymphatic system",
    2: "Lymphatic vs. blood capillaries",
    3: "Primary vs. secondary lymphatic structures",
    4: "Right lymphatic duct vs. thoracic duct",
    5: "Signs of inflammation (rubor, calor, dolor)",
    6: "Layers of the GI wall, in order",
    7: "Regions of the stomach",
    8: "Technical name for chewing",
    9: "The esophageal hiatus",
    10: "Digestive enzymes and where they work",
    11: "What carbs, proteins and lipids break down into",
    12: "The peritoneum and its purpose",
    13: "Plicae circulares vs. rugae",
    14: "Small vs. large intestine sections",
    15: "Small intestine regions, in order",
    16: "Large intestine regions, in order",
    17: "Which enzyme breaks down what",
    18: "Fat-soluble vs. water-soluble vitamins",
    19: "Hormones of digestion",
    20: "Order nutrients are digested and absorbed",
    21: "Innate or adaptive? First-line barriers",
    22: "Innate or adaptive? Second-line cells",
    23: "Innate or adaptive? Inflammation and fever",
    24: "Innate or adaptive? T cells and B cells",
    25: "Innate, adaptive or both? Immunity types",
}

B = Bank()
add = B.add

# ---------- 1. Two jobs of the lymphatic system ----------
add(1, "What are the two main jobs of the lymphatic system?", "Return excess tissue fluid to the blood, and defend the body (immunity)",
    ["Pump blood and carry oxygen", "Digest fats and store bile", "Make red blood cells and clot blood"], "Drainage (fluid return) and defense.", "L22, slides 4–7")
add(1, "Excess interstitial fluid that enters a lymphatic vessel is called:", "Lymph",
    ["Plasma", "Chyme", "Serous fluid"], "Once tissue fluid is inside a lymphatic vessel, it's lymph.", "L22, slides 4–7")
add(1, "Why does returning tissue fluid to the blood matter?", "It keeps blood volume up",
    ["It lowers body temperature", "It speeds up digestion", "It makes new red blood cells"], "About 3 L a day leaks out of blood capillaries; lymph vessels bring it back.", "L22, slides 4–7")
add(1, "If the lymphatic system can't drain an area, fluid builds up in the tissues. This is:", "Lymphedema",
    ["Lymphoma", "Cardiac tamponade", "Pulmonary congestion"], "Lymphedema = swelling from poor lymph drainage.", "L22, slide 17")
add(1, "The defense job of the lymphatic system includes:", "Housing immune cells and cleaning lymph in lymph nodes",
    ["Pumping blood to the lungs", "Producing digestive enzymes", "Storing glycogen"], "Lymphatic organs make, mature and house immune cells; nodes filter lymph.", "L22, slides 4–7")
add(1, "About how much fluid do lymphatic vessels return to the blood each day?", "About 3 liters",
    ["About 30 mL", "About 50 liters", "About 300 liters"], "Roughly 3 L of fluid leaks from capillaries daily and is returned as lymph.", "L22, slides 4–7")

# ---------- 2. Lymphatic vs. blood capillaries ----------
add(2, "Where are lymphatic capillaries located?", "Between tissue cells, alongside blood capillaries",
    ["Inside the heart chambers", "Only in the bone marrow", "Inside red blood cells"], "They weave between tissue cells and blood capillaries.", "L22, slides 8–10")
add(2, "How is a lymphatic capillary different from a blood capillary?", "It is blind (closed) at one end and doesn't connect to blood capillaries",
    ["It connects an arteriole directly to a venule", "It has thick smooth muscle walls", "It carries blood away from the heart"], "Blood capillaries are part of a loop; lymphatic capillaries start blind.", "L22, slides 8–10")
add(2, "Which capillaries are MORE permeable?", "Lymphatic capillaries",
    ["Blood capillaries", "They are equally permeable", "Neither lets fluid in"], "Lymphatic capillaries are extremely permeable.", "L22, slides 8–10")
add(2, "What lets fluid into a lymphatic capillary but stops it leaking back out?", "Overlapping endothelial cells that act as one-way mini-valves",
    ["Thick elastic walls", "Heart pressure", "Red blood cells plugging the gaps"], "The overlapping edges flap open inward only.", "L22, slides 8–10")
add(2, "What moves lymph forward, since there's no pump?", "Skeletal muscle contraction and breathing, with one-way valves",
    ["The heart's left ventricle", "Gravity alone", "Peristalsis of the stomach"], "Lymph flow is low-pressure and one way, toward the heart.", "L22, slides 8–10")
add(2, "Which statement is TRUE?", "Blood capillaries are pumped by the heart; lymphatic capillaries are not",
    ["Both are pumped by the heart", "Lymphatic capillaries carry red blood cells", "Lymph flows in both directions"], "Lymph moves one way, toward the heart, without a pump.", "L22, slides 8–10")

# ---------- 3. Primary vs. secondary lymphatic structures ----------
add(3, "Which is a PRIMARY lymphatic structure?", "Thymus",
    ["Lymph node", "Spleen", "Tonsil"], "Primary structures make or mature lymphocytes: red bone marrow and thymus.", "L22, slides 18–19")
add(3, "Lymph nodes are:", "Secondary lymphatic structures",
    ["Primary lymphatic structures", "Digestive organs", "Endocrine glands"], "Secondary: WBCs pass through and immune responses start.", "L22, slides 20–23")
add(3, "What do primary lymphatic structures do?", "Make and mature the lymphocytes (WBCs)",
    ["Filter lymph and house WBCs that pass through", "Store bile", "Absorb fats"], "Primary = production.", "L22, slides 18–19")
add(3, "What happens in secondary lymphatic structures?", "WBCs pass through and immune responses start",
    ["Stem cells first make all blood cells", "T cells first mature", "Digestive enzymes are made"], "Nodes, spleen, tonsils and MALT house immune cells.", "L22, slides 20–29")
add(3, "Red bone marrow is a primary lymphatic structure because it:", "Makes all the formed elements, including lymphocytes",
    ["Filters old red blood cells", "Traps bacteria in the throat", "Stores lymph"], "Every blood cell starts in red bone marrow.", "L22, slides 18–19")
add(3, "Where do T cells mature?", "Thymus",
    ["Spleen", "Tonsils", "Peyer's patches"], "T for Thymus.", "L22, slides 18–19")
add(3, "Which group is ALL secondary lymphatic structures?", "Lymph nodes, spleen, tonsils, Peyer's patches",
    ["Thymus, red bone marrow, spleen", "Thymus, lymph nodes, tonsils", "Red bone marrow, appendix, thymus"], "Only the thymus and red bone marrow are primary.", "L22, slides 18–29")

# ---------- 4. Right lymphatic duct vs. thoracic duct ----------
add(4, "The right lymphatic duct drains:", "The right upper quadrant: right head, neck, arm and thorax",
    ["The whole right side of the body", "Both legs and the abdomen", "The left arm only"], "Just one quarter of the body.", "L22, slides 11–16")
add(4, "The thoracic duct drains:", "Everything except the right upper quadrant",
    ["Only the right arm", "Only the head", "Only the lungs"], "Left upper quadrant, abdomen and both legs: about three quarters of the body.", "L22, slides 11–16")
add(4, "Which is the largest lymphatic duct?", "Thoracic duct",
    ["Right lymphatic duct", "Cisterna chyli", "Jugular trunk"], "The thoracic (left) duct is the largest.", "L22, slides 11–16")
add(4, "The thoracic duct begins at a sac called the:", "Cisterna chyli",
    ["Esophageal hiatus", "Ileocecal valve", "Pericardial cavity"], "It collects lymph from the small intestine and both legs.", "L22, slides 11–16")
add(4, "Lymph from the LEFT leg reaches the blood through the:", "Thoracic duct",
    ["Right lymphatic duct", "Hepatic portal vein", "Pulmonary vein"], "Both legs drain to the thoracic duct.", "L22, slides 11–16")
add(4, "Where do the lymphatic ducts empty?", "Into veins where the internal jugular and subclavian veins meet",
    ["Into the right atrium directly", "Into the stomach", "Into the aorta"], "Right duct on the right side, thoracic duct on the left.", "L22, slides 11–16")

# ---------- 5. Signs of inflammation ----------
add(5, "Rubor means:", "Redness",
    ["Heat", "Pain", "Swelling"], "Rubor = red.", "L22, slides 37–38")
add(5, "Calor means:", "Heat",
    ["Redness", "Pain", "Loss of function"], "Calor = heat (think calories).", "L22, slides 37–38")
add(5, "Dolor means:", "Pain",
    ["Heat", "Swelling", "Redness"], "Dolor = pain.", "L22, slides 37–38")
add(5, "Which of these is NOT a cardinal sign of inflammation?", "Fever throughout the whole body",
    ["Redness", "Swelling", "Pain"], "The cardinal signs are local: redness, heat, swelling, pain (and loss of function).", "L22, slides 37–38")
add(5, "Which chemical causes the redness, heat and swelling of inflammation?", "Histamine",
    ["Insulin", "Pepsin", "Bile"], "Histamine dilates vessels and makes capillaries leaky. Kinins cause the pain.", "L22, slides 37–38")
add(5, "Tumor, as a sign of inflammation, means:", "Swelling",
    ["Cancer", "Pain", "Redness"], "In this context tumor = swelling, not a growth.", "L22, slides 37–38")
add(5, "Loss of function in an inflamed joint comes from:", "Swelling and pain together",
    ["Redness alone", "Low blood sugar", "Fat-soluble vitamins"], "Swelling plus pain limit movement.", "L22, slides 37–38")

# ---------- 6. Layers of the GI wall ----------
add(6, "Which GI layer touches the lumen?", "Mucosa",
    ["Submucosa", "Muscularis externa", "Serosa"], "The mucosa lines the lumen.", "L23, slides 14–15")
add(6, "Put the GI wall layers in order from the lumen outward:", "Mucosa, submucosa, muscularis externa, serosa/adventitia",
    ["Serosa, muscularis externa, submucosa, mucosa", "Submucosa, mucosa, serosa, muscularis externa", "Mucosa, muscularis externa, submucosa, serosa"], "My Sister Makes Sandwiches.", "L23, slides 14–21")
add(6, "Which is the outermost layer of the GI wall?", "Serosa / adventitia",
    ["Mucosa", "Submucosa", "Lamina propria"], "Serosa below the diaphragm; adventitia on the esophagus.", "L23, slides 20–21")
add(6, "Which layer is responsible for motility (moving food along)?", "Muscularis externa",
    ["Mucosa", "Serosa", "Submucosa"], "Inner circular and outer longitudinal smooth muscle.", "L23, slides 16–19")
add(6, "Which layer holds nerves, large blood vessels, lymphatics and glands?", "Submucosa",
    ["Mucosa", "Serosa", "Muscularis externa"], "Areolar connective tissue just outside the mucosa.", "L23, slides 16–19")
add(6, "Which layer comes right after the mucosa, moving outward?", "Submucosa",
    ["Serosa", "Muscularis externa", "Peritoneum"], "Sub- means under: it sits right under the mucosa.", "L23, slides 16–19")

# ---------- 7. Regions of the stomach ----------
add(7, "Put the stomach regions in order, from the esophagus:", "Cardia, fundus, body, pylorus",
    ["Fundus, cardia, pylorus, body", "Pylorus, body, fundus, cardia", "Body, cardia, fundus, pylorus"], "Can Fred Bring Pizza?", "L23, slides 34–36")
add(7, "Which stomach region is the dome above the entry?", "Fundus",
    ["Cardia", "Pylorus", "Body"], "The fundus bulges up beside the cardia.", "L23, slides 34–36")
add(7, "Which stomach region empties into the duodenum?", "Pylorus",
    ["Cardia", "Fundus", "Body"], "The pylorus funnels chyme through the pyloric sphincter.", "L23, slides 34–36")
add(7, "Which region is the narrow entry from the esophagus?", "Cardia",
    ["Fundus", "Body", "Pylorus"], "Cardia sits near the heart (cardi-).", "L23, slides 34–36")
add(7, "Which is the largest region of the stomach?", "Body",
    ["Cardia", "Pylorus", "Fundus"], "The body is the main middle portion.", "L23, slides 34–36")
add(7, "Which sphincter controls emptying of the stomach into the small intestine?", "Pyloric sphincter",
    ["Cardiac sphincter", "Ileocecal valve", "Anal sphincter"], "The cardiac sphincter guards the entry; the pyloric guards the exit.", "L23, slides 37–38")

# ---------- 8. Chewing ----------
add(8, "What is the technical name for chewing?", "Mastication",
    ["Deglutition", "Peristalsis", "Defecation"], "Mastication = chewing.", "L23, slides 26–29")
add(8, "Deglutition means:", "Swallowing",
    ["Chewing", "Vomiting", "Absorbing"], "Don't mix it up with mastication (chewing).", "L23, slides 26–29")
add(8, "Mastication is which kind of digestion?", "Mechanical",
    ["Chemical", "Hormonal", "Enzymatic"], "Chewing breaks food into smaller pieces.", "L23, slides 26–29")
add(8, "What does mastication do for digestion?", "Increases the food's surface area for enzymes",
    ["Absorbs nutrients into the blood", "Kills all bacteria", "Activates pepsin"], "Smaller pieces = more surface for enzymes.", "L23, slides 26–29")
add(8, "A client says chewing hurts near the jaw joint. Which process is affected?", "Mastication",
    ["Deglutition", "Defecation", "Segmentation"], "Chewing = mastication.", "L23, slides 26–29")

# ---------- 9. Esophageal hiatus ----------
add(9, "What passes through the esophageal hiatus?", "The esophagus",
    ["The aorta's coronary branches", "The trachea", "The spinal cord"], "The hiatus is the opening in the diaphragm for the esophagus.", "L23, slides 32–33")
add(9, "The esophageal hiatus is an opening in the:", "Diaphragm",
    ["Stomach wall", "Pyloric sphincter", "Pericardium"], "It lets the esophagus pass from the thorax into the abdomen.", "L23, slides 32–33")
add(9, "In a hiatal hernia, what pushes up through the hiatus?", "Part of the stomach",
    ["The liver", "The small intestine", "The spleen"], "The stomach slides up into the thoracic cavity.", "L23, slides 32–33")
add(9, "The esophageal hiatus connects which two body cavities?", "Thoracic and abdominal",
    ["Cranial and thoracic", "Abdominal and pelvic", "Pericardial and pleural"], "The diaphragm separates thorax from abdomen.", "L23, slides 32–33")
add(9, "A hiatal hernia moves part of the stomach into the:", "Thoracic cavity",
    ["Pelvic cavity", "Cranial cavity", "Small intestine"], "Up through the diaphragm.", "L23, slides 32–33")

# ---------- 10. Enzymes and where they work ----------
add(10, "Where is pepsin found?", "Stomach",
    ["Mouth", "Small intestine", "Large intestine"], "Chief cells release pepsinogen; HCl activates it to pepsin.", "L23, slides 39–42")
add(10, "Where does salivary amylase work?", "Mouth",
    ["Stomach", "Large intestine", "Gallbladder"], "It starts carbohydrate digestion in the mouth.", "L23, slides 26–29")
add(10, "Which organ makes trypsin (as trypsinogen)?", "Pancreas",
    ["Stomach", "Liver", "Salivary glands"], "Trypsin works in the small intestine.", "L24, slides 22–24")
add(10, "Where does pancreatic lipase do its work?", "Small intestine",
    ["Stomach", "Mouth", "Esophagus"], "Pancreatic juice reaches the duodenum.", "L24, slides 22–24")
add(10, "Which cells make pepsinogen?", "Chief cells",
    ["Parietal cells", "G cells", "Goblet cells"], "Parietal cells make HCl, which activates it.", "L23, slides 39–42")
add(10, "What activates pepsinogen into pepsin?", "Hydrochloric acid (HCl)",
    ["Bile", "Insulin", "Salivary amylase"], "The acid in the stomach converts it.", "L23, slides 39–42")
add(10, "Which organ makes enzymes for EVERY type of macronutrient?", "Pancreas",
    ["Stomach", "Liver", "Gallbladder"], "Amylase, trypsin, lipase and nucleases.", "L24, slides 22–24")

# ---------- 11. Breakdown products ----------
add(11, "Carbohydrates break down into:", "Glucose (simple sugars)",
    ["Amino acids", "Fatty acids and glycerol", "Nucleotides"], "All sugars except cellulose end up as glucose.", "L25, slide 5")
add(11, "Proteins break down into:", "Amino acids",
    ["Glucose", "Fatty acids and glycerol", "Bile salts"], "Amino acids are protein building blocks.", "L25, slides 6–7")
add(11, "Lipids break down into:", "Fatty acids and glycerol",
    ["Amino acids", "Glucose", "Cholesterol only"], "Lipase splits fats into fatty acids and glycerol.", "L25, slides 8–10")
add(11, "Amino acids come from digesting:", "Proteins",
    ["Carbohydrates", "Lipids", "Vitamins"], "Protein → amino acids.", "L25, slides 6–7")
add(11, "Glycerol comes from digesting:", "Lipids (fats)",
    ["Proteins", "Starch", "Vitamin C"], "Fats → fatty acids + glycerol.", "L25, slides 8–10")
add(11, "Which pairing is correct?", "Starch → glucose",
    ["Protein → glucose", "Fat → amino acids", "Starch → fatty acids"], "Carbs → glucose; protein → amino acids; fat → fatty acids + glycerol.", "L23, slides 4–6")

# ---------- 12. Peritoneum ----------
add(12, "What is the peritoneum?", "The serous membrane of the abdominal cavity",
    ["The innermost layer of the stomach", "The muscle that separates thorax and abdomen", "A lymph node in the intestine"], "Serous membrane: parietal and visceral layers.", "L23, slides 20–21")
add(12, "What is the main purpose of the peritoneum's serous fluid?", "Reduce friction between the organs and the abdominal wall",
    ["Digest fats", "Make antibodies", "Absorb nutrients"], "Serous fluid lubricates.", "L23, slides 20–21")
add(12, "The parietal peritoneum lines the:", "Abdominal wall",
    ["Outer surface of the organs", "Inside of the stomach", "Heart"], "Parietal = wall.", "L23, slides 20–21")
add(12, "The visceral peritoneum covering the organs is also called the:", "Serosa",
    ["Mucosa", "Submucosa", "Lamina propria"], "It's the outer layer of GI organs below the diaphragm.", "L23, slides 20–21")
add(12, "Inflammation of the peritoneum, as after a ruptured appendix, is:", "Peritonitis",
    ["Pericarditis", "Gastritis", "Lymphedema"], "Bacteria spill into the abdomen.", "L24, slide 9")
add(12, "The space between the parietal and visceral peritoneum is the:", "Peritoneal cavity",
    ["Pericardial cavity", "Lumen", "Cisterna chyli"], "It holds a thin layer of serous fluid.", "L23, slides 20–21")

# ---------- 13. Plicae circulares vs. rugae ----------
add(13, "Rugae are found in the:", "Stomach",
    ["Small intestine", "Large intestine", "Esophagus"], "Folds that let the stomach stretch.", "L23, slides 37–38")
add(13, "Plicae circulares are found in the:", "Small intestine",
    ["Stomach", "Large intestine", "Mouth"], "Most numerous in the duodenum and jejunum.", "L24, slides 7–8")
add(13, "What is the job of rugae?", "Let the stomach stretch to hold more food",
    ["Absorb nutrients", "Slow chyme like speed bumps", "Make bile"], "They flatten as the stomach fills.", "L23, slides 37–38")
add(13, "What is the job of plicae circulares?", "Slow chyme and add surface area for absorption",
    ["Let the stomach stretch", "Make hydrochloric acid", "Store feces"], "Speed bumps that increase surface area.", "L24, slides 7–8")
add(13, "Which folds are permanent and include the submucosa?", "Plicae circulares",
    ["Rugae", "Haustra", "Villi"], "Rugae are mucosal folds that disappear when the stomach is full.", "L24, slides 7–8")
add(13, "Rugae are visible:", "Only when the stomach is empty",
    ["Only when the stomach is full", "Only in the small intestine", "All the time, never changing"], "They flatten out as the stomach stretches.", "L23, slides 37–38")
add(13, "Put these in order from largest to smallest: villi, microvilli, plicae circulares", "Plicae circulares, villi, microvilli",
    ["Villi, plicae circulares, microvilli", "Microvilli, villi, plicae circulares", "Villi, microvilli, plicae circulares"], "Three levels of folding add surface area.", "L24, slides 7–8")

# ---------- 14. Small vs. large intestine sections ----------
add(14, "Which is part of the SMALL intestine?", "Jejunum",
    ["Cecum", "Sigmoid colon", "Rectum"], "Duodenum, jejunum, ileum.", "L24, slides 5–6")
add(14, "Which is part of the LARGE intestine?", "Cecum",
    ["Duodenum", "Ileum", "Jejunum"], "The large intestine starts at the cecum.", "L24, slides 9–14")
add(14, "The appendix hangs from the:", "Cecum",
    ["Duodenum", "Sigmoid colon", "Stomach"], "In the lower right quadrant.", "L24, slide 9")
add(14, "Which valve separates the small and large intestine?", "Ileocecal valve",
    ["Pyloric sphincter", "Cardiac sphincter", "Mitral valve"], "Between the ileum and the cecum.", "L24, slides 5–6")
add(14, "Which group lists ONLY small intestine sections?", "Duodenum, jejunum, ileum",
    ["Cecum, colon, rectum", "Duodenum, cecum, ileum", "Jejunum, sigmoid colon, rectum"], "Don't Jump In.", "L24, slides 5–6")
add(14, "Which group lists ONLY large intestine sections?", "Cecum, colon, rectum, anal canal",
    ["Duodenum, jejunum, ileum", "Ileum, cecum, duodenum", "Pylorus, colon, rectum"], "The large intestine runs from cecum to anal canal.", "L24, slides 9–14")

# ---------- 15. Small intestine regions, in order ----------
add(15, "Put the small intestine regions in order:", "Duodenum, jejunum, ileum",
    ["Jejunum, duodenum, ileum", "Ileum, jejunum, duodenum", "Duodenum, ileum, jejunum"], "Don't Jump In.", "L24, slides 5–6")
add(15, "Which is the FIRST part of the small intestine?", "Duodenum",
    ["Jejunum", "Ileum", "Cecum"], "It receives chyme from the pylorus.", "L24, slides 5–6")
add(15, "Which is the LAST (and longest) part of the small intestine?", "Ileum",
    ["Duodenum", "Jejunum", "Cecum"], "About 11 feet; ends at the ileocecal valve.", "L24, slides 5–6")
add(15, "Which section is in the middle of the small intestine?", "Jejunum",
    ["Duodenum", "Ileum", "Transverse colon"], "Duodenum → jejunum → ileum.", "L24, slides 5–6")
add(15, "Which part of the small intestine receives bile and pancreatic juice?", "Duodenum",
    ["Jejunum", "Ileum", "Cecum"], "It wraps around the head of the pancreas.", "L24, slides 5–6")
add(15, "Which part of the small intestine has the most villi?", "Jejunum",
    ["Duodenum", "Ileum", "Cecum"], "The jejunum is the main absorption zone.", "L24, slides 5–6")

# ---------- 16. Large intestine regions, in order ----------
add(16, "What comes right after the cecum?", "Ascending colon",
    ["Transverse colon", "Sigmoid colon", "Ileum"], "Cecum → ascending → transverse → descending → sigmoid.", "L24, slides 9–14")
add(16, "What comes right after the transverse colon?", "Descending colon",
    ["Ascending colon", "Sigmoid colon", "Rectum"], "Transverse → descending → sigmoid.", "L24, slides 10–14")
add(16, "Which part of the colon connects to the rectum?", "Sigmoid colon",
    ["Ascending colon", "Transverse colon", "Cecum"], "The S-shaped sigmoid leads into the rectum.", "L24, slides 10–14")
add(16, "Put the large intestine in order:", "Cecum, ascending, transverse, descending, sigmoid, rectum, anal canal",
    ["Cecum, descending, transverse, ascending, sigmoid, rectum, anal canal", "Ascending, cecum, transverse, sigmoid, descending, rectum, anal canal", "Rectum, sigmoid, descending, transverse, ascending, cecum, anal canal"], "Cats Always Take Dogs' Snacks Right Away.", "L24, slides 9–14")
add(16, "Which is the LAST part of the large intestine?", "Anal canal",
    ["Rectum", "Sigmoid colon", "Cecum"], "Rectum → anal canal.", "L24, slides 10–14")
add(16, "The hepatic (right colic) flexure is the bend between the:", "Ascending and transverse colon",
    ["Transverse and descending colon", "Descending and sigmoid colon", "Ileum and cecum"], "It sits near the liver.", "L24, slides 10–14")
add(16, "In abdominal massage you follow the colon in order. Which direction does the ascending colon run?", "Up the right side",
    ["Down the left side", "Across the top", "Down the right side"], "Ascending = up the right; transverse = across; descending = down the left.", "L24, slides 10–14")

# ---------- 17. Which enzyme breaks down what ----------
add(17, "Amylase breaks down:", "Carbohydrates (starch)",
    ["Proteins", "Lipids", "Nucleic acids"], "Salivary and pancreatic amylase both digest carbs.", "L23, slides 26–29")
add(17, "Pepsin breaks down:", "Proteins",
    ["Carbohydrates", "Lipids", "Vitamins"], "Pepsin starts protein digestion in the stomach.", "L23, slides 39–42")
add(17, "Trypsin breaks down:", "Proteins",
    ["Fats", "Starch", "DNA"], "A pancreatic protein enzyme.", "L24, slides 22–24")
add(17, "Lipase breaks down:", "Lipids (fats)",
    ["Proteins", "Carbohydrates", "Nucleic acids"], "Lip- = lipid.", "L24, slides 22–24")
add(17, "Which enzyme STARTS carbohydrate digestion?", "Salivary amylase",
    ["Pepsin", "Trypsin", "Lipase"], "Carb digestion starts in the mouth.", "L23, slides 26–29")
add(17, "Bile helps fat digestion by:", "Emulsifying fat into small droplets (it is not an enzyme)",
    ["Breaking fats into amino acids", "Digesting starch", "Activating pepsin"], "The liver makes it, the gallbladder stores it.", "L24, slides 18–21")
add(17, "Which pairing is WRONG?", "Lipase: proteins",
    ["Pepsin: proteins", "Amylase: carbohydrates", "Trypsin: proteins"], "Lipase digests lipids.", "L24, slides 22–24")

# ---------- 18. Vitamins ----------
add(18, "Which vitamins are fat-soluble?", "A, D, E, K",
    ["B and C", "A, B, C, D", "C, D, E"], "ADEK stays; B and C wash away.", "L25, slides 11–14")
add(18, "Which vitamins are water-soluble?", "B vitamins and C",
    ["A and D", "E and K", "A, D, E, K"], "Not stored; extra leaves in the urine.", "L25, slides 11–14")
add(18, "Which type of vitamin can build up to toxic levels?", "Fat-soluble",
    ["Water-soluble", "Neither", "Only vitamin C"], "They're stored in fat and the liver.", "L25, slides 11–14")
add(18, "Why do you need water-soluble vitamins every day?", "The body doesn't store them; extra leaves in urine",
    ["They're stored in fat for years", "They're made by the liver", "They're only found in red meat"], "A steady supply from the diet is needed.", "L25, slides 11–14")
add(18, "Vitamin K is:", "Fat-soluble",
    ["Water-soluble", "A mineral", "An enzyme"], "A, D, E, K are fat-soluble.", "L25, slides 11–14")
add(18, "Vitamin C is:", "Water-soluble",
    ["Fat-soluble", "Stored in the liver for months", "A mineral"], "B and C are water-soluble.", "L25, slides 11–14")

# ---------- 19. Hormones of digestion ----------
add(19, "Which hormone speeds up stomach motility and secretions?", "Gastrin",
    ["Secretin", "CCK", "Insulin"], "Gastrin, from the stomach, is released when food arrives.", "L23, slides 39–44")
add(19, "Which hormone makes the gallbladder release bile?", "CCK (cholecystokinin)",
    ["Gastrin", "Secretin", "Glucagon"], "Chole = bile.", "L24, slides 27–28")
add(19, "Acidic chyme entering the small intestine triggers which hormone?", "Secretin",
    ["Gastrin", "CCK", "ADH"], "Secretin answers acid: liver and pancreas release alkaline fluid.", "L24, slides 27–28")
add(19, "Fatty acids and amino acids entering the small intestine trigger:", "CCK",
    ["Gastrin", "Secretin", "Pepsin"], "CCK slows the stomach and releases bile and pancreatic enzymes.", "L24, slides 27–28")
add(19, "Which hormone is made by the STOMACH?", "Gastrin",
    ["Secretin", "CCK", "Insulin"], "G cells in gastric glands make gastrin. CCK and secretin come from the small intestine.", "L23, slides 39–42")
add(19, "Which two hormones SLOW the stomach down?", "CCK and secretin",
    ["Gastrin and secretin", "Gastrin and CCK", "Insulin and glucagon"], "Both come from the small intestine.", "L23, slides 43–44")
add(19, "Secretin makes the pancreas release:", "Alkaline (bicarbonate-rich) fluid",
    ["Pepsin", "Hydrochloric acid", "Bile"], "To neutralize acidic chyme.", "L24, slides 27–28")

# ---------- 20. Order nutrients are digested and absorbed ----------
add(20, "In what order are nutrients digested and absorbed?", "Carbohydrates, then protein, then fat",
    ["Fat, then protein, then carbohydrates", "Protein, then fat, then carbohydrates", "All at the same time"], "Carbs leave the stomach fastest; fat slowest.", "L23, slides 43–44")
add(20, "Which nutrient leaves the stomach most SLOWLY?", "Fat",
    ["Carbohydrates", "Protein", "Water"], "Fat triggers CCK, which slows the stomach.", "L23, slides 43–44")
add(20, "Which nutrient is digested and absorbed FIRST?", "Carbohydrates (glucose)",
    ["Protein", "Fat", "Fat-soluble vitamins"], "Carbs start in the mouth and leave the stomach first.", "L23, slides 43–44")
add(20, "Why does a fatty meal stay in the stomach longer?", "Fat in the small intestine triggers CCK, which slows the stomach",
    ["Fat activates gastrin", "Fat is digested in the mouth", "Fat can't pass the pyloric sphincter at all"], "CCK decreases stomach motility.", "L23, slides 43–44")
add(20, "Chemical digestion of each nutrient begins where?", "Carbs: mouth. Protein: stomach. Fat: small intestine",
    ["Carbs: stomach. Protein: mouth. Fat: large intestine", "All in the stomach", "All in the small intestine"], "Same order: carbs, protein, fat.", "L23, slides 26–29, 39–42; L24, slide 4")
add(20, "Which nutrient comes in the MIDDLE of the digestion order?", "Protein",
    ["Carbohydrates", "Fat", "Vitamins"], "Carbs → protein → fat.", "L23, slides 43–44")

# ---------- 21. First-line barriers ----------
add(21, "Intact skin blocking microbes is:", "Innate (first line)",
    ["Adaptive", "Both", "Neither"], "Barriers are innate.", "L22, slide 35")
add(21, "Mucus trapping dust in the airways is:", "Innate (first line)",
    ["Adaptive", "Both", "Humoral immunity"], "Mucous membranes are a first-line barrier.", "L22, slide 35")
add(21, "Lysozyme in tears, sweat and saliva is:", "Innate (first line)",
    ["Adaptive", "Both", "Cell-mediated immunity"], "An antimicrobial chemical barrier.", "L22, slide 35")
add(21, "The acidic pH of the skin is:", "Innate (first line)",
    ["Adaptive", "Both", "Artificial active immunity"], "Skin oil keeps pH low, a chemical barrier.", "L22, slide 35")
add(21, "Stomach acid killing swallowed bacteria is:", "Innate",
    ["Adaptive", "Both", "Passive immunity"], "A nonspecific chemical barrier.", "L22, slide 35")
add(21, "Which describes the first line of defense?", "Innate, nonspecific barriers like skin and mucous membranes",
    ["Adaptive T cells and B cells", "Antibodies from a vaccine", "Memory cells"], "First and second lines are innate.", "L22, slides 31–35")

# ---------- 22. Second-line cells ----------
add(22, "Neutrophils eating bacteria is:", "Innate (second line)",
    ["Adaptive", "Both", "Humoral immunity"], "Phagocytes are nonspecific.", "L22, slide 36")
add(22, "Natural killer (NK) cells destroying a virus-infected cell is:", "Innate",
    ["Adaptive", "Both", "Humoral"], "NK cells are lymphocytes, but they are not T or B cells. They're innate.", "L22, slide 36")
add(22, "Eosinophils attacking a parasitic worm is:", "Innate",
    ["Adaptive", "Both", "Artificial passive immunity"], "A nonspecific second-line cell.", "L22, slide 36")
add(22, "A macrophage eating debris is:", "Innate",
    ["Adaptive", "Neither", "Humoral"], "Phagocytosis is innate. (Presenting antigens to T cells is where it links to adaptive.)", "L22, slide 36")
add(22, "Which cell is a lymphocyte but still part of INNATE immunity?", "Natural killer (NK) cell",
    ["Helper T cell", "Plasma cell", "Memory B cell"], "Only T and B cells are adaptive.", "L22, slide 36")
add(22, "The second line of defense is:", "Innate: phagocytes, NK cells, inflammation, fever",
    ["Adaptive: antibodies only", "The skin and mucous membranes", "Vaccines"], "Second line = nonspecific internal defenses.", "L22, slides 31–38")

# ---------- 23. Inflammation and fever ----------
add(23, "Redness and swelling around a splinter is:", "Innate (inflammation)",
    ["Adaptive", "Both", "Humoral immunity"], "Inflammation is a second-line, nonspecific response.", "L22, slides 37–38")
add(23, "Histamine making capillaries leaky is part of:", "Innate immunity",
    ["Adaptive immunity", "Both", "Neither"], "It drives inflammation.", "L22, slides 37–38")
add(23, "A fever during an infection is:", "Innate",
    ["Adaptive", "Both", "Passive immunity"], "Fever is a nonspecific second-line defense.", "L22, slides 31–38")
add(23, "Is inflammation specific to one pathogen?", "No, it is nonspecific (innate)",
    ["Yes, it is specific (adaptive)", "Only after a vaccine", "Only in the lymph nodes"], "The same response to any injury or invader.", "L22, slides 37–38")
add(23, "WBCs squeezing out of a capillary into an inflamed area (diapedesis) is:", "Innate",
    ["Adaptive", "Both", "Humoral"], "A step in inflammation.", "L22, slides 37–38")
add(23, "Does inflammation have memory?", "No: innate responses have no memory",
    ["Yes: it gets faster each time", "Only in children", "Only for viruses"], "Memory belongs to adaptive immunity.", "L22, slides 31–38")

# ---------- 24. T cells and B cells ----------
add(24, "Helper T cells starting the immune response is:", "Adaptive (cell-mediated)",
    ["Innate", "Both", "First line"], "Only T and B cells are adaptive.", "L22, slides 39–41")
add(24, "Cytotoxic T cells destroying an infected cell is:", "Adaptive (cell-mediated)",
    ["Innate", "Both", "First line"], "Specific to one antigen.", "L22, slides 39–41")
add(24, "Plasma cells making antibodies is:", "Adaptive (humoral)",
    ["Innate", "Both", "Second line"], "Plasma cells come from B cells.", "L22, slides 42–44")
add(24, "Memory B cells giving a faster response the second time is:", "Adaptive",
    ["Innate", "Both", "Neither"], "Memory is the hallmark of adaptive immunity.", "L22, slides 42–44")
add(24, "Which cells are the ONLY adaptive immune cells?", "T cells and B cells",
    ["Neutrophils and macrophages", "NK cells and eosinophils", "Red blood cells and platelets"], "Everything else is innate.", "L22, slides 31–34")
add(24, "Antibody-mediated immunity is also called:", "Humoral immunity",
    ["Cell-mediated immunity", "First-line defense", "Inflammation"], "B cells → plasma cells → antibodies in body fluids.", "L22, slides 42–44")
add(24, "T cell immunity is also called:", "Cell-mediated immunity",
    ["Humoral immunity", "Inflammation", "Passive immunity"], "T cells act directly on cells.", "L22, slides 39–41")

# ---------- 25. Innate, adaptive or both? Immunity types ----------
add(25, "A macrophage presenting an antigen to a helper T cell is:", "Both",
    ["Innate only", "Adaptive only", "Neither"], "Macrophages are innate phagocytes that hand antigens to the adaptive system.", "L22, slides 33, 39–41")
add(25, "A flu vaccine gives which kind of immunity?", "Adaptive: artificial active",
    ["Innate", "Adaptive: natural passive", "Adaptive: artificial passive"], "Your own body makes antibodies and memory cells.", "L22, slides 42–44")
add(25, "A baby getting antibodies through breast milk is:", "Adaptive: natural passive",
    ["Innate", "Adaptive: artificial active", "Adaptive: natural active"], "Borrowed antibodies, no memory made.", "L22, slides 42–44")
add(25, "Antivenom after a snake bite is:", "Adaptive: artificial passive",
    ["Innate", "Adaptive: natural active", "Adaptive: artificial active"], "Ready-made antibodies given by injection.", "L22, slides 42–44")
add(25, "Getting chickenpox and then being immune is:", "Adaptive: natural active",
    ["Innate", "Adaptive: artificial passive", "Adaptive: natural passive"], "Your body made the antibodies after a real infection.", "L22, slides 42–44")
add(25, "Which feature belongs ONLY to adaptive immunity?", "Memory",
    ["Phagocytosis", "Inflammation", "Physical barriers"], "Innate has no memory.", "L22, slides 31–34")
add(25, "Which cell links innate and adaptive immunity?", "Macrophage",
    ["Neutrophil", "Red blood cell", "Platelet"], "It eats invaders (innate) and presents antigens to T cells (adaptive).", "L22, slides 33, 39–41")

QUIZ = {"id": "q7", "title": "A&P Quiz #7", "lectures": "Lymphatic, Immune & Digestive System 1", "sub": "Lymphatic, Immune & Digestive System 1",
        "units": {"L22": "Lymphatic & Immune", "L23": "Digestive System 1", "L24": "Digestive: intestines, liver, pancreas", "L25": "Nutrition (vitamins)"},
        "note": "Quiz date: Tue 12/22. Topics follow the instructor's 25 review hints.",
        "topics": TOPICS, "questions": B.Q, "guide": GUIDE, "story": "r7"}
