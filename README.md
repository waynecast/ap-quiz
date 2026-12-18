# A&P Practice

Mobile-friendly practice quizzes for NYIM A&P.

**Use it:** https://waynecast.github.io/ap-quiz/
Direct links: [Quiz #7](https://waynecast.github.io/ap-quiz/#q7) · [Quiz #7 study guide](https://waynecast.github.io/ap-quiz/#q7-guide) · [Quiz #6](https://waynecast.github.io/ap-quiz/#q6) · [Quiz #6 study guide](https://waynecast.github.io/ap-quiz/#q6-guide) · [Quiz #5](https://waynecast.github.io/ap-quiz/#q5) · [Midterm](https://waynecast.github.io/ap-quiz/#mid) · [Quiz #4](https://waynecast.github.io/ap-quiz/#q4) · [Quiz #3](https://waynecast.github.io/ap-quiz/#q3) · [Quiz #2](https://waynecast.github.io/ap-quiz/#q2) · [Quiz #1](https://waynecast.github.io/ap-quiz/#q1)

| Quiz | Lectures | Subjects |
|---|---|---|
| **Quiz #7** | 22–25 | Lymphatic & Immune, Digestive I & II, vitamins. 25 topics from the instructor's review hints, an in-app study guide, flashcards, and a narrated quiz review |
| Quiz #6 | 18–21 | Heart, Conduction & Cardiac Cycle, Heart Function (CO, BP, hormones), Blood Vessels. 25 topics from the instructor's review hints, an in-app study guide, flashcards, and generated cardiac-output math |
| Quiz #5 | 13 | Muscle Tissue (quiz moved to Mon 12/7 and set to the Muscle Tissue lecture by the study guide) |
| Midterm | 1–15 | 50-question practice midterm: 40 written questions across every lecture (extra weight on Muscle Tissue and Endocrine, which had no quiz), then 10 diagram questions on 2 of 4 diagrams (pelvis, scapula, tibia/fibula, humerus), a new pair each time |
| Quiz #1 | 1–3 | Intro to A&P, Atoms & Molecules, Biochemistry & Cells |
| Quiz #2 | 4–6 | Cells, Tissues, Skin & Body Membranes |
| Quiz #3 | 7–9 | Skeletal System, Skull, Spine (with handout diagram matching) |
| Quiz #4 | 10–12 | Upper Extremity, Lower Extremity, Joints (with humerus, femur, forearm, leg, hand, foot, scapula, pelvis and shoulder-girdle diagram matching) |

- **Practice quiz:** one question per study-guide topic, in order. A new random set every time, with shuffled answer choices.
- **Practice by subject:** 20 random questions from one lecture (e.g. just Tissues).
- **Drill one topic:** every question for a single study-guide topic.
- **Flashcards:** every quiz has a deck (all cards, by lecture, or by topic). Tap to flip, then Got it or Again; "Again" cards come back at the end. Shuffle, reverse, and "only cards I haven't gotten yet" options. The skull and spine cards show the handout diagram.
- **Study guide** (Quiz #6 on): every review topic with the answer, tables and slide source, in the app.
- **Lecture stories:** the Today quiz card and each quiz's page list the narrated story for every lecture on that quiz (from the quiz's `units`), with **Play all** to hear them back to back (`story.html#pl:p22,p23,p24,p25`) or one lecture on its own. Lectures 1–15 use the midterm lecture stories.
- **Review missed:** retry the questions you got wrong in each quiz. Progress is stored only in your own browser.
- Each answer shows a short explanation and the lecture/slide it comes from.
- **Home tabs**: *Today* (what's relevant right now: the next lecture's pre-brief, the after-class quick check, the next quiz, built from `schedule.json`), *Practice* (quizzes; first-half quizzes are folded away), *Listen* (`story.html`), *Lab* (`diagrams.html`). The tab bar and episode unlock logic live in `tabs.js`.
- **Listen** (`story.html`): a narrated **pre-brief** for each A&P lecture from Lecture 17 on, based on the slides, unlocking at 6 AM the day before class. Each one opens with a client case, maps the lecture, calls back to earlier lectures, walks the deck in slide order (slide numbers on screen), adds a clearly marked *beyond the slides* massage segment, and ends with a spoken quick check and recap. Pronunciation guides appear under a term the first time it's said. The 20 midterm stories (5 *Connections* + Lectures 1–15) are kept under "Midterm stories". Deep links: `story.html#p17`, or `story.html#p17/check` to jump to the quick check. Add `?preview=1` to see episodes before they unlock (`?preview=0` to turn it off).
- **Diagram Lab** (`diagrams.html`): the four midterm diagrams (pelvis, scapula, tibia/fibula, humerus). Study (tap dots), Find it (tap where a term is), Name it (pick the term for a lit-up spot), and Match the list (exam style: handout numbers plus the terminology list). Hotspot coordinates live in `tools/diagrams/diagram_coords.py`; `build_clean.py` paints the printed labels out of the handout images for Find it / Name it.
- Add it to your phone's home screen to open it like an app. It also works offline after the first visit.

## Editing questions

Each quiz has its own bank in `banks/` (`quiz1.py` … `quiz7.py`). The in-app study guides live in `banks/guide_q6.py` and `banks/guide_q7.py`. Diagram topics (Quiz #3 topics 12–25, Quiz #4 topics 11–25) are generated from the label keys in each bank and show the class handout image from `img/`. Quiz #4's keys match the completed class diagrams. Each question is one `add(...)` call:

```python
add(TOPIC_NUMBER, "Question?", "Correct answer",
    ["Wrong 1", "Wrong 2", "Wrong 3"], "Explanation.", "L4, slide 3")
```

Flashcards live in `banks/cards_qN.py`, one `(topic, front, back, source)` line per card. Quiz #3's skull and spine cards are generated from the label keys in `quiz3.py`.

Run `python3 build.py` to regenerate `questions.json`, then commit and push. To add a new quiz, create `banks/quizN.py` and `banks/cards_qN.py` (copy an existing one), then add both to `QUIZZES` in `build.py`.

The midterm bank is `banks/midterm.py`. It reuses questions from the quiz banks by topic and adds new ones for compact bone, glands, hormones (matching the class Hormones chart) and muscle. Diagram questions carry a `dg` tag; the app picks 2 diagrams per exam (`dgTopics` / `dgNames` in the bank).

The older cumulative exam mode is built in but switched off. Set `EXAM_MODE = true` in `index.html` to turn it on before an exam.

Generated questions (in `index.html`): Quiz #1 topics 4 (atomic mass/number) and 21 (pH); Quiz #2 topic 5 (DNA/RNA base pairing with random sequences); Quiz #6 topic 16 (cardiac output = HR × SV, solving for CO, SV or HR).

Unofficial study aid made by a student. Not affiliated with or reviewed by NYIM.

## Listen / Story mode

Pre-brief scripts are `stories/src/pNN.py` (group `prebrief`, with `release` and `lecture_date`). Scenes carry `seg` (case, map, callback, core, table, check, recap) and `slide`; a line can be `{"pause": 4}` for the quick-check silence. `pron.py` holds IPA fixes for the narrator (`IPA`) and the on-screen guides (`RESPELL`). After narrating, run `python3 stories/src/check_pron.py stories/pNN.json`: Whisper transcribes the episode without any hints and flags medical terms it didn't hear as written.


Each story is a Python script in `stories/src/` (`calcium.py`, `t_*.py` threads, `l01.py`–`l15.py` lectures) (scenes with a lecture tag, title, image, key terms and short lines). `stories/src/build_story.py` narrates every line with the Kokoro neural voice (`kokoro-onnx`), joins them into one MP3 and writes the JSON cue sheet the player uses to sync the captions. Images live in `img/story/`. Run `stories/src/publish.sh` to narrate new or edited scripts and rebuild `stories/index.json` (needs `kokoro-onnx` and the model in `~/.cache/kokoro`).
