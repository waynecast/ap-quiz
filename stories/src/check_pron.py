"""Pronunciation check: transcribe a narrated episode with Whisper and flag
medical terms that the transcript doesn't contain where the script says them.

usage: python3 check_pron.py stories/p17.json [model]   (default model: small.en)

Whisper gets no hint about the vocabulary, so it has to hear each term on its own.
A term counts as heard if a close match (similarity >= 0.75) appears in the
transcript within the line's time window (+/- 1.5 s). Flagged terms are worth a
listen; Whisper also misses some correctly spoken rare words.
"""
import json, re, sys, os, difflib, subprocess
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pron import IPA, RESPELL
from faster_whisper import WhisperModel

cue = json.load(open(sys.argv[1]))
model = sys.argv[2] if len(sys.argv) > 2 else "small.en"
mp3 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[1]))), cue["audio"])

# terms to check: everything we have a pronunciation for, plus long words (likely technical)
VOCAB = {w.lower() for w in IPA} | {w.lower() for w in RESPELL}
WORD = re.compile(r"[A-Za-z][A-Za-z'-]+")

def norm(w): return re.sub(r"[^a-z]", "", w.lower())

w = WhisperModel(model, device="cpu", compute_type="int8")
pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp3, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                     capture_output=True, check=True).stdout
audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
segs, _ = w.transcribe(audio, language="en", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
words = [(x.start, x.end, norm(x.word)) for s in segs for x in s.words]

def heard(term, t0, t1):
    if term.startswith("ACR:"):   # acronyms must come back exactly ("EAPO" is not "EPO")
        a = norm(term[4:])
        near = [wd for (s, e, wd) in words if e >= t0 - 1.5 and s <= t1 + 1.5]
        joined = " ".join(near).replace(" ", "")
        ok = any(wd in (a, a + "s") for wd in near) or a in joined   # "a b" counts as "AB"
        return ok, 1.0 if ok else 0.0
    parts = [norm(p) for p in term.split()]
    cand = [wd for (s, e, wd) in words if e >= t0 - 1.5 and s <= t1 + 1.5]
    joined = "".join(cand)
    for p in parts:
        best = max([difflib.SequenceMatcher(None, p, c).ratio() for c in cand] + [0])
        # also allow Whisper splitting one word into pieces
        if best < 0.75 and p not in joined:
            return False, best
    return True, 1.0

flags, checked = [], 0
for sc in cue["scenes"]:
    for ln in sc["lines"]:
        if ln.get("pause"): continue
        text = ln.get("say") or re.sub(r"\*\*", "", ln["text"])
        found = set()
        for term in sorted(VOCAB, key=len, reverse=True):
            if re.search(r"(?<![a-z])" + re.escape(term) + r"(e?s)?(?![a-z])", text.lower()) and not any(term in f for f in found):
                found.add(term)
        for tok in re.findall(r"(?<![A-Za-z])[A-Z]{2,5}(?![a-z])", text):
            found.add("ACR:" + tok)
        for tok in WORD.findall(text):
            if len(tok) >= 11 and tok.lower() not in found: found.add(tok.lower())
        for term in found:
            checked += 1
            ok, score = heard(term, ln["start"], ln["end"])
            if not ok:
                near = " ".join(wd for (s, e, wd) in words if e >= ln["start"] - .5 and s <= ln["end"] + .5)
                flags.append((ln["start"], term, round(score, 2), near))

print(f"{cue['id']}: checked {checked} term mentions, flagged {len(flags)}")
for t, term, score, near in flags:
    print(f"  {int(t)//60}:{int(t)%60:02d}  {term!r} (best match {score})  heard: …{near[:110]}…")
