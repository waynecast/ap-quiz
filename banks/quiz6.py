# A&P Quiz #6 question bank (Lectures 18-21: Heart, Conduction & Cardiac Cycle, Heart Function, Blood Vessels). Built by build.py.
# Topics follow the instructor's 25 review hints (Quiz #6, Tue 12/15/2026).
# Format per question: topic, q (prompt), a (correct answer), w (wrong answers), e (explanation), s (source)
# Sources cite slide POSITION in the deck. L18 = CV System I (Heart), L19 = CV System II (Conduction & Cardiac Cycle),
# L20 = Heart Function, L21 = Blood Vessels. Topic 16 also gets generated cardiac-output math questions (index.html).
from banks.common import Bank
from banks.guide_q6 import GUIDE

TOPICS = {
    1: "Left- vs. right-sided heart failure",
    2: "Bicuspid vs. tricuspid; which is the mitral",
    3: "Which way arteries and veins carry blood",
    4: "The pericardial cavity (and cardiac tamponade)",
    5: "Heart sounds + when each valve is open/closed",
    6: "Order the valves open and close (cardiac cycle)",
    7: "What creates the 1st and 2nd heart sounds",
    8: "Conduction system: SA node, AV node, bundle of His, Purkinje",
    9: "Location of the SA node",
    10: "Heart rate terms: tachycardia, bradycardia, flutter",
    11: "What each conduction part does",
    12: "Stroke volume, heart rate, cardiac output",
    13: "The cardiac output formula",
    14: "What affects blood pressure (the DEViL)",
    15: "Hormones that raise or lower BP",
    16: "Calculating cardiac output (with units)",
    17: "Systole vs. diastole",
    18: "Pressure: arteries vs. capillaries vs. veins",
    19: "Branches off the aorta",
    20: "Arteries vs. veins",
    21: "Arteries vs. capillaries vs. veins",
    22: "Oxygenated vs. deoxygenated vessels + the exception",
    23: "Longest vein in the body",
    24: "Heart failure (again)",
    25: "Circle of Willis",
}

B = Bank()
add = B.add

# ---------- 1. Left vs. right heart failure ----------
add(1, "A client has bilateral swollen ankles with pitting edema of the legs. Which condition does this point to?", "Right-sided heart failure",
    ["Left-sided heart failure", "Cardiac tamponade", "Pericarditis"], "Right side fails → blood backs up into the body → pedal (pitting) edema in the legs.", "L18, slide 46")
add(1, "What is the main sign of LEFT-sided heart failure?", "Pulmonary congestion (lungs fill with blood)",
    ["Bilateral pitting edema of the ankles", "A heart murmur", "Bradycardia"], "Left = Lungs. The left side receives blood from the lungs, so when it fails blood backs up there.", "L18, slide 46")
add(1, "The slide sums up right-sided heart failure in two words as:", "Pedal edema",
    ["Pulmonary congestion", "Cardiac tamponade", "Coronary occlusion"], "Right sided heart failure = pedal edema; left sided = pulmonary congestion.", "L18, slide 44")
add(1, "Right-sided heart failure means which part of the heart is not pumping properly?", "The side that pumps blood to the lungs (pulmonary circuit)",
    ["The side that pumps blood to the body (systemic circuit)", "The coronary arteries", "The SA node"], "The right side is the pulmonary circuit: it receives deoxygenated blood from the body and pumps it to the lungs.", "L18, slides 44, 46")
add(1, "Left-sided heart failure affects which circuit?", "Systemic circuit",
    ["Pulmonary circuit", "Coronary circuit", "Hepatic portal circuit"], "The left side receives oxygenated blood from the lungs and pumps it to the body: the systemic circuit.", "L18, slide 44")
add(1, "Which memory trick matches heart failure to its sign?", "Left = Lungs; Right = legs (swollen ankles)",
    ["Left = legs; Right = lungs", "Left = liver; Right = lungs", "Both sides = swollen ankles"], "Left failure → pulmonary congestion. Right failure → pitting edema of the legs.", "L18, slide 46")

# ---------- 2. Bicuspid vs. tricuspid; mitral ----------
add(2, "Which valve is also called the mitral valve?", "Bicuspid (left AV) valve",
    ["Tricuspid (right AV) valve", "Aortic semilunar valve", "Pulmonary semilunar valve"], "LAB RAT: Left AV = Bicuspid (mitral). Right AV = Tricuspid.", "L18, slide 21")
add(2, "The tricuspid valve sits between:", "Right atrium and right ventricle",
    ["Left atrium and left ventricle", "Right ventricle and pulmonary trunk", "Left ventricle and aorta"], "Right AV valve = tricuspid.", "L18, slide 21")
add(2, "The bicuspid valve sits between:", "Left atrium and left ventricle",
    ["Right atrium and right ventricle", "Left ventricle and aorta", "Right ventricle and pulmonary trunk"], "Left AV valve = bicuspid = mitral.", "L18, slide 21")
add(2, "What does the memory trick \"LAB RAT\" stand for?", "Left AV = Bicuspid; Right AV = Tricuspid",
    ["Left Atrium Beats; Right Atrium Talks", "Left Aorta = Bicuspid; Right Aorta = Tricuspid", "Left AV = Tricuspid; Right AV = Bicuspid"], "L-A-B: Left Atrioventricular is Bicuspid. R-A-T: Right Atrioventricular is Tricuspid.", "L18, slide 21")
add(2, "The bicuspid and tricuspid valves are both what type of valve?", "Atrioventricular (AV) valves",
    ["Semilunar valves", "Venous valves", "Coronary valves"], "Both sit between an atrium and a ventricle. Semilunar valves sit between a ventricle and a great artery.", "L18, slide 21")
add(2, "Blood from the lungs passes through which valve to reach the left ventricle?", "Bicuspid (mitral)",
    ["Tricuspid", "Pulmonary semilunar", "Aortic semilunar"], "Pulmonary veins → left atrium → bicuspid (mitral) → left ventricle.", "L18, slide 37")
add(2, "What keeps the AV valves from flipping back into the atria when the ventricles contract?", "Chordae tendineae (pulled by papillary muscles)",
    ["Trabeculae carneae", "The interatrial septum", "The coronary sinus"], "Chordae tendineae are collagen strands attached to the AV valve flaps; papillary muscles anchor them.", "L18, slide 22")

# ---------- 3. Direction of arteries and veins ----------
add(3, "Arteries always carry blood:", "Away from the heart",
    ["Toward the heart", "Only to the lungs", "Only from the lungs"], "Arteries go Away. Direction is the rule; oxygen level has an exception.", "L21, slide 12")
add(3, "Veins always carry blood:", "Toward the heart",
    ["Away from the heart", "Only to the lungs", "Only to the body"], "Veins Visit the heart: they carry blood back to the heart from the capillaries.", "L21, slide 17")
add(3, "The pulmonary arteries carry blood from:", "The heart to the lungs",
    ["The lungs to the heart", "The heart to the body", "The body to the heart"], "Still arteries, still away from the heart. They go right ventricle → pulmonary trunk → lungs.", "L18, slide 30")
add(3, "The pulmonary veins carry blood from:", "The lungs to the heart",
    ["The heart to the lungs", "The body to the heart", "The heart to the body"], "Veins carry blood to the heart: lungs → pulmonary veins → left atrium.", "L18, slide 37")
add(3, "Arteries carry blood from the heart to the:", "Capillaries",
    ["Venules", "Veins", "Atria"], "Heart → arteries → arterioles → capillaries → venules → veins → heart.", "L21, slide 12")
add(3, "Why are vessels named 'artery' or 'vein'?", "By the direction blood flows relative to the heart",
    ["By whether the blood is oxygenated", "By the size of the vessel", "By how many tunics the wall has"], "Away from heart = artery; to heart = vein. That's why the pulmonary vessels break the oxygen rule.", "L21, slides 10, 20")

# ---------- 4. Pericardial cavity ----------
add(4, "Where is the pericardial cavity?", "Between the parietal and visceral layers of the serous pericardium",
    ["Between the fibrous pericardium and the diaphragm", "Inside the ventricles", "Between the myocardium and endocardium"], "The two serous layers enclose a thin space holding serous fluid.", "L18, slide 9")
add(4, "What normally fills the pericardial cavity?", "Serous fluid that lubricates the heart",
    ["Blood", "Air", "Lymph"], "A small amount of serous fluid reduces friction with every heartbeat.", "L18, slide 9")
add(4, "Too much fluid (blood) in the pericardial cavity compresses the heart. This is:", "Cardiac tamponade",
    ["Pericarditis", "Heart murmur", "Atrial fibrillation"], "Tamponade = compression of the heart by fluid in the pericardial cavity.", "L18, slide 12")
add(4, "Pericarditis is linked to which change in the pericardial cavity?", "Too little serous fluid, so the layers rub or stick",
    ["Too much blood in the cavity", "Air in the cavity", "A blocked coronary artery"], "Decreased serous fluid → layers stick together or rub as the heart beats → inflammation.", "L18, slide 12")
add(4, "The visceral layer of the serous pericardium is also called the:", "Epicardium",
    ["Myocardium", "Endocardium", "Fibrous pericardium"], "Visceral serous pericardium = epicardium, attached to the heart itself.", "L18, slides 9, 11")
add(4, "Which pericardium layer is outermost?", "Fibrous pericardium",
    ["Parietal serous pericardium", "Visceral serous pericardium", "Epicardium"], "Fibrous (dense irregular CT) → parietal serous → visceral serous (epicardium).", "L18, slide 8")

# ---------- 5. Heart sounds + valves open/closed ----------
add(5, "During ventricular ejection, which valves are open?", "Semilunar valves open; AV valves closed",
    ["AV valves open; semilunar valves closed", "All four valves open", "All four valves closed"], "Ventricles push blood into the arteries, so the semilunar valves open and the AV valves stay shut.", "L19, slide 31")
add(5, "During atrial contraction (ventricles filling), which valves are open?", "AV valves open; semilunar valves closed",
    ["Semilunar valves open; AV valves closed", "All four valves open", "All four valves closed"], "Blood moves atria → ventricles through the open AV valves.", "L19, slide 27")
add(5, "During isovolumetric contraction, the valves are:", "All closed (AV valves just closed)",
    ["AV open, semilunar closed", "AV closed, semilunar open", "All open"], "The ventricles start squeezing a sealed chamber: no blood moves yet.", "L19, slide 29")
add(5, "During isovolumetric relaxation, the valves are:", "All closed (semilunar valves just closed)",
    ["AV open, semilunar closed", "AV closed, semilunar open", "All open"], "The semilunar valves snap shut as the ventricles relax; the AV valves haven't opened yet.", "L19, slide 33")
add(5, "An AV valve opens when:", "Atrial pressure is greater than ventricular pressure",
    ["Ventricular pressure is greater than atrial pressure", "Arterial pressure is greater than ventricular pressure", "The SA node fires"], "Blood flows from higher to lower pressure.", "L19, slide 25")
add(5, "A semilunar valve opens when:", "Ventricular pressure is greater than arterial pressure",
    ["Arterial pressure is greater than ventricular pressure", "Atrial pressure is greater than ventricular pressure", "The atria contract"], "Ventricle pressure has to beat the pressure in the aorta or pulmonary trunk.", "L19, slide 25")
add(5, "Which statement is ALWAYS true in the cardiac cycle?", "The AV valves and semilunar valves are never open at the same time",
    ["The atria and ventricles contract together", "All four valves open together during ejection", "The tricuspid opens before the bicuspid"], "AV valves move together, semilunar valves move together, and the two sets are never open at once.", "L19, slide 38")

# ---------- 6. Order of the cardiac cycle ----------
add(6, "Which phase comes right after isovolumetric contraction?", "Ventricular ejection",
    ["Atrial contraction", "Isovolumetric relaxation", "Passive ventricular filling"], "Atrial contraction → isovolumetric contraction → ejection → isovolumetric relaxation → passive filling.", "L19, slide 26")
add(6, "Which phase comes right after ventricular ejection?", "Isovolumetric relaxation",
    ["Isovolumetric contraction", "Atrial contraction", "Passive ventricular filling"], "Once blood is ejected, the ventricles relax and the semilunar valves close.", "L19, slide 26")
add(6, "What is the first phase of the cardiac cycle as taught?", "Atrial contraction (ventricles filling)",
    ["Ventricular ejection", "Isovolumetric relaxation", "Isovolumetric contraction"], "The atria 'top off' the ventricles first.", "L19, slide 26")
add(6, "Which valves close FIRST once the ventricles begin to contract?", "AV valves (tricuspid and bicuspid)",
    ["Semilunar valves", "Aortic valve only", "Pulmonary valve only"], "Ventricular pressure rises above atrial pressure → AV valves shut (LUB).", "L19, slide 29")
add(6, "Which valves open right after isovolumetric relaxation ends?", "AV valves",
    ["Semilunar valves", "All four valves", "None; the cycle stops"], "Ventricles relax until their pressure drops below the atria, then the AV valves open for filling.", "L19, slide 35")
add(6, "In which phase does blood move passively from the atria to the ventricles thanks to gravity?", "Atrial relaxation & ventricular filling",
    ["Atrial contraction", "Isovolumetric contraction", "Ventricular ejection"], "Both chambers relax; AV valves open; blood flows down.", "L19, slide 35")

# ---------- 7. What creates S1 and S2 ----------
add(7, "The first heart sound, \"LUB,\" is made by:", "The AV valves closing",
    ["The semilunar valves closing", "The AV valves opening", "The atria contracting"], "Heart sounds come from valves CLOSING. LUB = AV valves at the start of ventricular contraction.", "L18, slide 26")
add(7, "The second heart sound, \"DUB,\" is made by:", "The semilunar valves closing",
    ["The AV valves closing", "The semilunar valves opening", "The ventricles contracting"], "DUB = aortic and pulmonary semilunar valves shutting as the ventricles relax.", "L18, slide 26")
add(7, "Heart sounds are produced by:", "Heart valves closing",
    ["Heart valves opening", "Blood hitting the pericardium", "The SA node firing"], "Both sounds are closures: LUB (AV) and DUB (semilunar).", "L18, slide 26")
add(7, "A heart murmur is:", "A sound made by a valve closing improperly",
    ["The normal second heart sound", "An irregular heart rhythm", "Fluid in the pericardial cavity"], "Improper closing lets blood leak back, making an extra sound.", "L18, slide 26")
add(7, "In which phase is the first heart sound heard?", "Isovolumetric contraction",
    ["Isovolumetric relaxation", "Ventricular ejection", "Atrial contraction"], "LUB marks the very start of ventricular contraction, when the AV valves close.", "L19, slide 29")
add(7, "In which phase is the second heart sound heard?", "Isovolumetric relaxation",
    ["Isovolumetric contraction", "Ventricular ejection", "Passive ventricular filling"], "DUB marks the semilunar valves closing as the ventricles relax.", "L19, slide 33")

# ---------- 8. Conduction system parts ----------
add(8, "What is the correct order of the heart's conduction pathway?", "SA node → AV node → bundle of His → bundle branches → Purkinje fibers",
    ["AV node → SA node → bundle of His → Purkinje fibers", "SA node → bundle of His → AV node → Purkinje fibers", "Purkinje fibers → bundle of His → AV node → SA node"], "Starts at the pacemaker (SA), pauses at the AV node, runs down the septum, spreads through the ventricles.", "L19, slide 5")
add(8, "Which structure is the pacemaker of the heart?", "SA node",
    ["AV node", "Bundle of His", "Purkinje fibers"], "The SA node sets the heartbeat at 60–100 impulses per minute.", "L19, slide 6")
add(8, "Which structure is the heart's 'delay station'?", "AV node",
    ["SA node", "Bundle of His", "Purkinje fibers"], "Smaller fibers and fewer gap junctions slow the signal.", "L19, slide 10")
add(8, "The bundle of His is also called the:", "Atrioventricular (AV) bundle",
    ["Sinoatrial bundle", "Internodal pathway", "Papillary bundle"], "It runs from the AV node into the interventricular septum.", "L19, slide 12")
add(8, "Why can the heart beat without nerve input?", "It has its own built-in (intrinsic) conduction system",
    ["The vagus nerve fires constantly", "The Purkinje fibers are skeletal muscle", "Blood pressure triggers each beat"], "Specialized cardiac cells start and conduct their own electrical signals.", "L19, slide 5")
add(8, "Where are the Purkinje fibers?", "Apex and walls of the ventricles",
    ["Posterior wall of the right atrium", "Floor of the right atrium", "Interatrial septum"], "They carry the signal through the ventricle walls, apex toward base.", "L19, slide 16")

# ---------- 9. Location of the SA node ----------
add(9, "Where is the SA node located?", "Posterior wall of the right atrium, next to the SVC entrance",
    ["Floor of the right atrium", "Interventricular septum", "Apex of the left ventricle"], "SA node = posterior right atrial wall by the superior vena cava.", "L19, slide 6")
add(9, "The SA node is in which chamber?", "Right atrium",
    ["Left atrium", "Right ventricle", "Left ventricle"], "Both nodes (SA and AV) are in the right atrium.", "L19, slide 6")
add(9, "The SA node sits next to the entrance of which vessel?", "Superior vena cava",
    ["Inferior vena cava", "Pulmonary trunk", "Coronary sinus"], "Adjacent to the SVC entrance.", "L19, slide 6")
add(9, "What is located on the FLOOR of the right atrium, between the right AV valve and the coronary sinus?", "AV node",
    ["SA node", "Bundle of His", "Purkinje fibers"], "Don't mix the two: SA = posterior wall near the SVC; AV = floor.", "L19, slide 10")
add(9, "The SA node is on which wall of the right atrium?", "Posterior wall",
    ["Anterior wall", "Floor", "Interatrial septum"], "Posterior wall, beside the superior vena cava.", "L19, slide 6")

# ---------- 10. Heart rate terms ----------
add(10, "A resting heart rate of 50 bpm is called:", "Bradycardia",
    ["Tachycardia", "Flutter", "Fibrillation"], "Bradycardia = slow, under 60 bpm at rest (\"Brady\" like Tom Brady).", "L19, slide 20")
add(10, "A resting heart rate of 115 bpm is called:", "Tachycardia",
    ["Bradycardia", "Flutter", "Normal sinus rhythm"], "Tachycardia = rapid, over 100 bpm at rest.", "L19, slide 20")
add(10, "A very, very rapid heart rate of more than 150–200 bpm (like a bird flapping its wings) is:", "Flutter",
    ["Tachycardia", "Bradycardia", "Murmur"], "Flutter is faster than tachycardia.", "L19, slide 20")
add(10, "Any abnormality in the heart's electrical activity, or irregular heartbeat, is called:", "Arrhythmia",
    ["Murmur", "Tamponade", "Hypertension"], "Tachycardia, bradycardia, flutter and fibrillation are all types of arrhythmia.", "L19, slide 20")
add(10, "Rapid, uncoordinated quivering of a heart chamber is called:", "Fibrillation",
    ["Flutter", "Bradycardia", "Tachycardia"], "V-fib is immediately deadly; A-fib is not necessarily life-threatening.", "L19, slide 22")
add(10, "Which arrhythmia is immediately deadly?", "Ventricular fibrillation (V-fib)",
    ["Atrial fibrillation (A-fib)", "Bradycardia", "Regular irregular arrhythmia"], "The ventricles are the major pumps; if they quiver, no blood is pumped.", "L19, slide 22")
add(10, "Tachycardia is defined as a resting heart rate above:", "100 bpm",
    ["60 bpm", "80 bpm", "150 bpm"], "Over 100 = tachycardia; under 60 = bradycardia.", "L19, slide 20")

# ---------- 11. What each conduction part does ----------
add(11, "Which part STARTS each heartbeat?", "SA node",
    ["AV node", "Bundle of His", "Purkinje fibers"], "The SA node is autorhythmic: it fires on its own 60–100 times a minute.", "L19, slide 6")
add(11, "What is the job of the AV node's delay?", "Lets the atria finish contracting and fill the ventricles before they contract",
    ["Makes both ventricles contract at the same time", "Starts the heartbeat", "Pulls the chordae tendineae taut"], "The pause keeps atria and ventricles from contracting together.", "L19, slide 10")
add(11, "Which structure makes both ventricles contract at the same time?", "Purkinje fibers",
    ["SA node", "AV node", "Internodal pathway"], "Purkinje fibers spread the signal through both ventricle walls at once, apex toward base.", "L19, slide 16")
add(11, "Which structure is the electrical connection between the atria and the ventricles?", "Bundle of His",
    ["SA node", "Purkinje fibers", "Coronary sinus"], "From the AV node it passes into the interventricular septum, then splits into bundle branches.", "L19, slide 12")
add(11, "Autorhythmicity means:", "Starting an action potential on its own, with no outside signal",
    ["Delaying a signal", "Contracting both ventricles at once", "Responding only to nerve impulses"], "The SA node's cells fire spontaneously.", "L19, slide 6")
add(11, "Which pathway spreads the signal through both atria and relays it to the AV node?", "Internodal pathway",
    ["Bundle branches", "Purkinje fibers", "Chordae tendineae"], "It distributes the action potential top-down across the atria via gap junctions.", "L19, slide 8")
add(11, "The bundle branches carry the impulse to the:", "Apex of the heart",
    ["Base of the heart", "SA node", "Right atrium"], "Right branch → right ventricle; left branch (bigger) → left ventricle, down to the apex.", "L19, slide 14")

# ---------- 12. SV, HR, CO definitions ----------
add(12, "Stroke volume is:", "The amount of blood ejected by a ventricle with each beat",
    ["The amount of blood pumped by the heart in one minute", "The number of beats per minute", "The pressure in the arteries during contraction"], "SV = per beat. Average 70 mL/beat.", "L20, slide 5")
add(12, "Cardiac output is:", "The amount of blood pumped by the heart in 1 minute",
    ["The amount of blood ejected with one beat", "The number of beats per minute", "The friction blood meets in vessels"], "CO is measured in liters per minute.", "L20, slide 4")
add(12, "Heart rate is:", "The number of beats per minute",
    ["The blood ejected per beat", "The blood pumped per minute", "The pressure in the ventricles"], "Average resting HR = 75 beats/min.", "L20, slide 5")
add(12, "What is the average resting stroke volume?", "70 mL per beat",
    ["7 mL per beat", "700 mL per beat", "5 L per beat"], "HR ~75 beats/min × SV ~70 mL/beat ≈ 5 L/min.", "L20, slide 5")
add(12, "What is the average resting heart rate given in lecture?", "75 beats/min",
    ["50 beats/min", "100 beats/min", "120 beats/min"], "Normal pulse is about 70–75 beats per minute.", "L20, slides 5, 16")
add(12, "Cardiac output measures:", "How effective the cardiovascular system is at moving blood through the body",
    ["How strong each heart valve is", "How much oxygen the lungs absorb", "How fast the SA node fires"], "It's the heart's pumping output per minute.", "L20, slide 4")

# ---------- 13. CO formula ----------
add(13, "Which formula is correct?", "CO = HR × SV",
    ["CO = HR ÷ SV", "SV = HR × CO", "HR = CO × SV"], "Cardiac output = heart rate × stroke volume.", "L20, slide 5")
add(13, "If heart rate goes UP and stroke volume stays the same, cardiac output:", "Goes up",
    ["Goes down", "Stays the same", "Drops to zero"], "CO = HR × SV, so raising either factor raises CO.", "L20, slide 6")
add(13, "If stroke volume drops and heart rate stays the same, cardiac output:", "Goes down",
    ["Goes up", "Stays the same", "Doubles"], "Less blood per beat × same beats = less blood per minute.", "L20, slide 6")
add(13, "The body changes cardiac output by changing:", "Heart rate and/or stroke volume",
    ["Blood viscosity and vessel length", "Only blood pressure", "Only the number of red blood cells"], "Those are the two factors in CO = HR × SV.", "L20, slide 6")
add(13, "To find stroke volume when you know cardiac output and heart rate:", "SV = CO ÷ HR",
    ["SV = CO × HR", "SV = HR ÷ CO", "SV = CO − HR"], "Rearranging CO = HR × SV.", "L20, slide 5")
add(13, "In CO = HR × SV, \"SV\" stands for:", "Stroke volume",
    ["Systolic value", "Systemic vessels", "Stroke velocity"], "Blood ejected per beat.", "L20, slide 5")

# ---------- 14. What affects BP (the DEViL) ----------
add(14, "What does \"the DEViL\" stand for?", "Diameter, Elasticity, Viscosity, Length",
    ["Diastole, Ejection, Volume, Lumen", "Diameter, Epinephrine, Volume, Lungs", "Density, Elasticity, Velocity, Length"], "The four factors that change peripheral resistance.", "L20, slide 25")
add(14, "What is the MAJOR way the body regulates peripheral resistance?", "Changing vessel diameter",
    ["Changing vessel length", "Changing blood viscosity", "Changing the number of valves"], "Vasoconstriction and vasodilation change diameter quickly.", "L20, slide 27")
add(14, "Vasoconstriction does what to blood pressure?", "Raises it (smaller diameter → more resistance)",
    ["Lowers it", "No change", "Stops blood flow completely"], "Decreased diameter → increased PR → increased BP.", "L20, slide 27")
add(14, "Thicker (more viscous) blood does what to blood pressure?", "Raises it",
    ["Lowers it", "No change", "Only changes diastolic pressure"], "Increased viscosity → increased PR → increased BP.", "L20, slide 26")
add(14, "Less elastic (stiffer) vessels do what to blood pressure?", "Raise it",
    ["Lower it", "No change", "Make it 120/80"], "Decreased elasticity → increased PR → increased BP.", "L20, slide 26")
add(14, "Which formula links blood pressure to cardiac output?", "BP = CO × PR",
    ["BP = CO ÷ PR", "BP = HR × SV", "BP = CO + BV"], "Blood pressure = cardiac output × peripheral resistance (and blood volume also changes BP).", "L20, slide 22")
add(14, "Which THREE things can the body change to change blood pressure?", "Cardiac output, peripheral resistance, blood volume",
    ["Heart sounds, valves, pulse points", "Diameter, pulse, temperature", "Atria, ventricles, valves"], "Raise any of them → BP goes up.", "L20, slide 22")
add(14, "Losing a lot of blood (hemorrhage) does what to blood pressure?", "Lowers it (less blood volume)",
    ["Raises it", "No change", "Only raises systolic pressure"], "Blood volume has a direct relationship with BP.", "L20, slide 23")

# ---------- 15. BP hormones ----------
add(15, "Which hormone LOWERS blood pressure?", "Atrial natriuretic factor (ANF)",
    ["Aldosterone", "Antidiuretic hormone (ADH)", "Epinephrine"], "ANF causes vasodilation and more urine, lowering blood volume. The other three raise BP.", "L20, slide 39")
add(15, "Epinephrine raises blood pressure by:", "Body-wide vasoconstriction and a faster heart rate",
    ["Making the kidneys release water", "Vasodilation", "Lowering blood volume"], "From the adrenal medulla: ↑ PR and ↑ HR → ↑ BP.", "L20, slide 36")
add(15, "ADH (antidiuretic hormone) raises blood pressure by:", "Making the kidneys retain water",
    ["Making the kidneys release sodium", "Dilating vessels", "Slowing the heart"], "More water kept → more blood volume → higher BP.", "L20, slide 37")
add(15, "Aldosterone raises blood pressure by:", "Making the kidneys retain sodium (Na+)",
    ["Increasing urine output", "Dilating vessels", "Slowing the heart rate"], "Water follows sodium → more blood volume → higher BP.", "L20, slide 38")
add(15, "Where does atrial natriuretic factor (ANF) come from?", "The atria of the heart",
    ["The adrenal cortex", "The posterior pituitary", "The adrenal medulla"], "It's the heart's own signal that blood volume is too high.", "L20, slide 39")
add(15, "Which hormone comes from the adrenal cortex and targets the kidneys to raise BP?", "Aldosterone",
    ["Epinephrine", "ANF", "ADH"], "Adrenal cortex → aldosterone → sodium retention.", "L20, slide 38")
add(15, "ADH is made by the hypothalamus and released by the:", "Posterior pituitary",
    ["Anterior pituitary", "Adrenal medulla", "Atria"], "In high amounts it's called vasopressin and also causes vasoconstriction.", "L20, slide 37")
add(15, "Which hormone comes from the adrenal medulla?", "Epinephrine",
    ["Aldosterone", "ADH", "ANF"], "Fight-or-flight hormone: vasoconstriction + faster heart rate.", "L20, slide 36")

# ---------- 16. Calculating CO (with units) — also generated in index.html ----------
add(16, "HR = 80 beats/min and SV = 70 mL/beat. What is the cardiac output?", "5.6 L/min",
    ["150 mL/min", "1.14 L/min", "56 L/min"], "80 × 70 = 5,600 mL/min = 5.6 L/min.", "L20, slide 5")
add(16, "HR = 75 beats/min and SV = 70 mL/beat. What is the cardiac output?", "5.25 L/min",
    ["145 mL/min", "52.5 L/min", "0.93 L/min"], "75 × 70 = 5,250 mL/min = 5.25 L/min.", "L20, slide 5")
add(16, "Cardiac output is usually expressed in:", "Liters per minute (L/min)",
    ["Beats per minute", "Millimeters of mercury (mmHg)", "Milliliters per beat"], "Blood (L) pumped per minute. HR is beats/min; SV is mL/beat; BP is mmHg.", "L20, slide 4")
add(16, "Stroke volume is measured in:", "mL per beat",
    ["Beats per minute", "Liters per minute", "mmHg"], "Average SV = 70 mL/beat.", "L20, slide 5")
add(16, "CO = 6,000 mL/min and HR = 100 beats/min. What is the stroke volume?", "60 mL/beat",
    ["600 mL/beat", "6 mL/beat", "16 mL/beat"], "SV = CO ÷ HR = 6,000 ÷ 100 = 60 mL/beat.", "L20, slide 5")
add(16, "How do you convert 4,200 mL/min to liters per minute?", "Divide by 1,000: 4.2 L/min",
    ["Multiply by 1,000: 4,200,000 L/min", "Divide by 100: 42 L/min", "Divide by 60: 70 L/min"], "1 L = 1,000 mL.", "L20, slide 4")

# ---------- 17. Systole vs. diastole ----------
add(17, "In a blood pressure of 120/80, the 120 is the:", "Systolic pressure, during ventricular contraction",
    ["Diastolic pressure, during ventricular relaxation", "Systolic pressure, during ventricular relaxation", "Diastolic pressure, during atrial contraction"], "Saints Over Devils: systolic (top, contraction) over diastolic (bottom, relaxation).", "L20, slide 19")
add(17, "Diastolic pressure is the pressure in the arteries when:", "The ventricles relax and fill",
    ["The ventricles contract", "The atria contract", "The AV valves close"], "Bottom number, normal ~80.", "L20, slide 19")
add(17, "Systole means:", "Contraction",
    ["Relaxation", "Filling", "Valve closing"], "Systole = contraction; diastole = relaxation.", "L19, slide 24")
add(17, "Diastole means:", "Relaxation",
    ["Contraction", "Ejection", "Valve opening"], "When not specified, systole and diastole refer to the ventricles.", "L19, slide 24")
add(17, "\"Saints Over Devils\" helps you remember:", "Systolic over diastolic (top number over bottom number)",
    ["Stroke volume over heart rate", "SA node over AV node", "Superior vena cava over descending aorta"], "BP is written systolic/diastolic, e.g. 120/80.", "L20, slide 19")
add(17, "When systole and diastole aren't specified, they refer to the:", "Ventricles",
    ["Atria", "Arteries", "Valves"], "The ventricles are the main pumping chambers.", "L19, slide 24")
add(17, "Hypertension is chronic blood pressure above:", "140/90",
    ["120/80", "90/60", "100/70"], "Systolic > 140, diastolic > 90. Hypotension is below 90/60.", "L20, slide 20")

# ---------- 18. Pressure in arteries vs. capillaries vs. veins ----------
add(18, "Which vessels have the HIGHEST blood pressure?", "Arteries",
    ["Veins", "Capillaries", "Venules"], "Arteries = high pressure, thick walls.", "L20, slide 18")
add(18, "Which vessels have the LOWEST blood pressure?", "Veins",
    ["Arteries", "Capillaries", "Arterioles"], "Veins = low pressure, which is why they need valves.", "L20, slide 18")
add(18, "Order the vessels from highest to lowest blood pressure:", "Arteries → capillaries → veins",
    ["Veins → capillaries → arteries", "Capillaries → arteries → veins", "Arteries → veins → capillaries"], "Pressure drops as blood moves away from the heart; the gradient pushes blood forward.", "L20, slide 18")
add(18, "Why do veins have valves?", "Their pressure is low, so valves keep blood from flowing backward",
    ["Their pressure is high", "To create the heart sounds", "To exchange gases"], "Low pressure + valves + skeletal muscle squeezing help venous return.", "L21, slide 17")
add(18, "What moves blood through the blood vessels?", "The blood pressure gradient (high to low)",
    ["Gravity alone", "The valves pumping", "The capillaries contracting"], "Blood flows from higher to lower pressure.", "L20, slide 18")
add(18, "Which artery characteristic goes with their high pressure?", "Thick walls with lots of tunica media",
    ["Thin walls with valves", "One layer of endothelium", "Almost no tunica media"], "Arteries: high pressure, thick wall, lots of smooth muscle, no valves.", "L21, slide 12")

# ---------- 19. Branches off the aorta ----------
add(19, "What are the first and only branches of the ascending aorta?", "Right and left coronary arteries",
    ["Brachiocephalic trunk and left subclavian", "Common carotid arteries", "Celiac trunk and renal arteries"], "They supply the heart wall itself.", "L18, slide 49")
add(19, "Which artery is the first branch of the aortic arch?", "Brachiocephalic trunk",
    ["Left common carotid", "Left subclavian", "Right coronary artery"], "Arch order: brachiocephalic trunk, left common carotid, left subclavian.", "L21, slide 29")
add(19, "What are the three branches of the aortic arch, in order?", "Brachiocephalic trunk, left common carotid, left subclavian",
    ["Right subclavian, right common carotid, left subclavian", "Left coronary, right coronary, brachiocephalic", "Celiac trunk, superior mesenteric, renal"], "The brachiocephalic trunk then splits into the right common carotid and right subclavian.", "L21, slide 29")
add(19, "The brachiocephalic trunk splits into:", "Right common carotid and right subclavian arteries",
    ["Left common carotid and left subclavian", "Right and left coronary arteries", "Vertebral and basilar arteries"], "Brachio (arm) + cephalic (head), on the right side.", "L21, slide 29")
add(19, "Which is the first branch of the abdominal aorta?", "Celiac trunk",
    ["Superior mesenteric artery", "Renal arteries", "Common iliac arteries"], "\"Can Some Rats Get Into Large Cages?\" Celiac, Superior mesenteric, Renal, Gonadal, Inferior mesenteric, Lumbar, Common iliacs.", "L21, slide 77")
add(19, "The abdominal aorta ends by splitting into the:", "Common iliac arteries",
    ["Femoral arteries", "Renal arteries", "Lumbar arteries"], "The common iliacs are its terminal branches.", "L21, slide 87")
add(19, "Which part of the aorta is ABOVE the diaphragm and supplies the chest wall and organs?", "Thoracic (descending) aorta",
    ["Abdominal aorta", "Ascending aorta", "Aortic arch"], "Below the diaphragm it becomes the abdominal aorta.", "L21, slide 72")

# ---------- 20. Arteries vs. veins ----------
add(20, "Which feature belongs to veins and NOT arteries?", "Valves",
    ["Thick tunica media", "High pressure", "Carrying blood away from the heart"], "Veins have valves similar to the heart's semilunar valves.", "L21, slide 20")
add(20, "The thickest layer in an ARTERY wall is the:", "Tunica media",
    ["Tunica externa", "Tunica intima", "Endocardium"], "Lots of smooth muscle for vasoconstriction and vasodilation.", "L21, slide 20")
add(20, "The thickest layer in a VEIN wall is the:", "Tunica externa",
    ["Tunica media", "Tunica intima", "Myocardium"], "Veins have almost no tunica media and a lot of tunica externa.", "L21, slides 17, 20")
add(20, "Compared to arteries, veins have:", "Thinner walls and lower pressure",
    ["Thicker walls and higher pressure", "No tunica externa", "No valves"], "Artery: thick, high pressure. Vein: thin, low pressure.", "L21, slide 20")
add(20, "Which type of artery is responsible for the pulse?", "Elastic (conducting) arteries",
    ["Muscular arteries", "Arterioles", "Venules"], "The biggest arteries, full of elastic tissue, stretch and recoil with each beat.", "L21, slide 13")
add(20, "The smallest veins that drain capillaries (and have no valves) are:", "Venules",
    ["Arterioles", "Sinusoids", "Capillary beds"], "Venules merge to form veins.", "L21, slide 18")

# ---------- 21. Arteries vs. capillaries vs. veins ----------
add(21, "Where does exchange of gases and nutrients between blood and tissue happen?", "Capillaries",
    ["Arteries", "Veins", "Venules"], "Capillary walls are one cell thick: perfect for exchange.", "L21, slide 21")
add(21, "Capillary walls are made of:", "Tunica intima only (one layer of simple squamous endothelium)",
    ["All three tunics", "Tunica media only", "Tunica externa only"], "Arteries and veins have three tunics; capillaries keep only the innermost.", "L21, slide 21")
add(21, "Capillaries connect:", "Arterioles to venules",
    ["Arteries to the heart", "Veins to the atria", "Venules to arteries"], "Artery → arteriole → capillary → venule → vein.", "L21, slide 21")
add(21, "Which are the SMALLEST blood vessels?", "Capillaries",
    ["Arterioles", "Venules", "Muscular arteries"], "Smallest vessels, built for exchange.", "L21, slide 21")
add(21, "Which list gives the three vessel types and their jobs correctly?", "Arteries carry blood away; capillaries exchange; veins return blood",
    ["Arteries exchange; capillaries return blood; veins carry blood away", "Arteries return blood; capillaries carry blood away; veins exchange", "All three exchange gases"], "Three types based on function.", "L21, slide 10")
add(21, "Which capillary type has pores (fenestrations) and is found in the kidneys and small intestine?", "Fenestrated",
    ["Continuous", "Sinusoidal", "Elastic"], "Fenestra = window.", "L21, slides 21–22")
add(21, "Which vessel type has valves?", "Veins",
    ["Arteries", "Capillaries", "Arterioles"], "Arteries and capillaries have none.", "L21, slides 12, 17")

# ---------- 22. Oxygenated vs. deoxygenated + the exception ----------
add(22, "Which vessels are the exception that carry OXYGENATED blood even though they are veins?", "Pulmonary veins",
    ["Venae cavae", "Coronary veins", "Jugular veins"], "Lungs → pulmonary veins → left atrium. The ONLY veins with oxygenated blood.", "L18, slide 37")
add(22, "Which arteries are the exception that carry DEOXYGENATED blood?", "Pulmonary arteries",
    ["Coronary arteries", "Carotid arteries", "Renal arteries"], "Right ventricle → pulmonary trunk → pulmonary arteries → lungs. The ONLY arteries with deoxygenated blood.", "L18, slide 30")
add(22, "In general, arteries carry ____ blood and veins carry ____ blood.", "Oxygenated; deoxygenated",
    ["Deoxygenated; oxygenated", "Oxygenated; oxygenated", "Deoxygenated; deoxygenated"], "True everywhere except the pulmonary vessels.", "L21, slide 20")
add(22, "Which vessel carries deoxygenated blood?", "Superior vena cava",
    ["Pulmonary vein", "Aorta", "Coronary artery"], "The SVC returns deoxygenated blood from the upper body to the right atrium.", "L18, slide 28")
add(22, "Which vessel carries oxygenated blood?", "Aorta",
    ["Pulmonary artery", "Inferior vena cava", "Pulmonary trunk"], "Left ventricle → aorta → body.", "L18, slide 37")
add(22, "How many pulmonary veins bring oxygenated blood into the left atrium?", "4 (two right, two left)",
    ["2", "1", "6"], "Two right and two left pulmonary veins.", "L18, slide 37")
add(22, "Why can a pulmonary artery carry deoxygenated blood and still be an artery?", "Arteries are defined by carrying blood AWAY from the heart",
    ["It has valves", "It's actually a vein", "It is part of the systemic circuit"], "Direction defines the vessel, not oxygen.", "L21, slides 12, 20")

# ---------- 23. Longest vein ----------
add(23, "What is the longest vein in the body?", "Great saphenous vein",
    ["Inferior vena cava", "Femoral vein", "Azygos vein"], "Great saphenous = longest. Inferior vena cava = largest.", "L21, slide 103")
add(23, "What is the LARGEST vein in the body?", "Inferior vena cava",
    ["Great saphenous vein", "Superior vena cava", "Femoral vein"], "Don't mix 'largest' (IVC) with 'longest' (great saphenous).", "L18, slide 28")
add(23, "Where does the great saphenous vein begin?", "Medial ankle",
    ["Lateral ankle", "Popliteal fossa", "Inguinal ligament"], "It runs up the medial leg and thigh.", "L21, slide 103")
add(23, "The great saphenous vein is:", "Superficial, medial, and not paired with an artery",
    ["Deep, lateral, and paired with the femoral artery", "In the arm", "A branch of the aorta"], "One of the 'special' superficial veins of the lower limb.", "L21, slide 103")
add(23, "The great saphenous vein drains into the:", "Femoral vein",
    ["Popliteal vein", "Inferior vena cava directly", "Posterior tibial vein"], "Great saphenous → femoral → external iliac → common iliac → IVC.", "L21, slide 103")

# ---------- 24. Heart failure (again) ----------
add(24, "Pulmonary congestion is the main sign of:", "Left-sided heart failure",
    ["Right-sided heart failure", "Bradycardia", "Hypotension"], "Left = Lungs. When the left side fails, blood backs up into the lungs.", "L18, slide 46")
add(24, "Pitting edema of the legs is the main sign of:", "Right-sided heart failure",
    ["Left-sided heart failure", "Cardiac tamponade", "Pericarditis"], "Right side fails → blood backs up into the body.", "L18, slide 46")
add(24, "A client's lungs are filling with blood. Which side of the heart is likely not pumping properly?", "Left side",
    ["Right side", "Both sides equally", "Neither; it's a valve murmur"], "The left side receives blood from the lungs; if it fails, blood backs up there.", "L18, slide 46")
add(24, "Bilateral swollen ankles point to failure of the side that:", "Receives blood from the body and pumps it to the lungs",
    ["Receives blood from the lungs and pumps it to the body", "Supplies the heart wall", "Sets the heartbeat"], "That's the right side (pulmonary circuit).", "L18, slide 44")
add(24, "Which pairing is correct?", "Right failure = pedal edema; left failure = pulmonary congestion",
    ["Right failure = pulmonary congestion; left failure = pedal edema", "Both = pulmonary congestion", "Both = pedal edema"], "Straight from the Circuits slide.", "L18, slide 44")

# ---------- 25. Circle of Willis ----------
add(25, "What is the Circle of Willis?", "An arterial ring (anastomosis) at the base of the brain",
    ["A group of veins draining the heart wall", "The conduction pathway between the atria", "A capillary bed in the kidneys"], "Formed by the basilar artery and the internal carotid arteries.", "L21, slide 38")
add(25, "What is the main function of the Circle of Willis?", "Backup (collateral) blood flow to the brain if one vessel is blocked",
    ["Draining blood from the brain", "Starting the heartbeat", "Filtering blood before it reaches the liver"], "It also evens out blood pressure to the brain.", "L21, slide 38")
add(25, "The Circle of Willis is formed by the fusion of the:", "Basilar artery and internal carotid arteries",
    ["External carotid and jugular veins", "Coronary arteries", "Subclavian and axillary arteries"], "Fed by the internal carotids and the vertebral arteries (which join into the basilar).", "L21, slide 38")
add(25, "Which arteries feed the Circle of Willis?", "Internal carotid and vertebral arteries",
    ["External carotid and facial arteries", "Coronary arteries", "Subclavian and brachial arteries"], "The vertebrals fuse into the basilar artery.", "L21, slide 38")
add(25, "An arterial anastomosis is:", "A connection between arteries that gives an alternate route for blood",
    ["A blocked artery", "A vein with valves", "A type of capillary"], "The Circle of Willis is the classic example, supplying the brain.", "L21, slide 38")

QUIZ = {"id": "q6", "title": "A&P Quiz #6", "lectures": "Lectures 18–21",
        "units": {"L18": "Heart", "L19": "Conduction & Cardiac Cycle", "L20": "Heart Function", "L21": "Blood Vessels"},
        "note": "Quiz date: Tue 12/15. Topics follow the instructor's 25 review hints.",
        "topics": TOPICS, "questions": B.Q, "guide": GUIDE, "story": "r6"}
