"""Build a Story mode episode: narrate each line with Kokoro, join into one
audio track, and write a JSON cue sheet (scene/line start and end times).

usage: python3 build_story.py <script_module> <out_dir> [voice]

Script format (stories/src/*.py defines STORY):
  scenes[]: lec, title, img, terms, lines; optional title_say.
  Pre-brief extras: seg (case/map/callback/core/table/ask/check/recap), slide ("16" or "4–6").
    When lec is missing it is derived: "L17 · Slide 16", "Beyond the slides", ...
  lines[]: "text with **bold**" | ("shown text", "spoken text") | {"pause": seconds}
  The first time a term from pron.RESPELL appears, its line gets a pronunciation guide.
"""
import importlib.util, json, re, subprocess, sys, os
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pron import to_phonemes, guides

mod_path, out_dir = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "af_heart"
spec = importlib.util.spec_from_file_location("s", mod_path)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
story = m.STORY

TTS = os.environ.get("KOKORO_DIR", "kokoro")  # folder with model.onnx + voices.bin
k = Kokoro(f"{TTS}/model.onnx", f"{TTS}/voices.bin")
SR = 24000
GAP_LINE, GAP_SCENE, GAP_TITLE, LEAD = 0.45, 1.1, 0.7, 0.4
SEG_TAG = {"case": "Before class", "map": "Today's map", "callback": "Callbacks",
           "table": "Beyond the slides", "ask": "Ask in class", "check": "After class", "recap": "After class"}

def strip(s):
    return re.sub(r"\*\*(.+?)\*\*", r"\1", s)

def speak(text):
    ph = to_phonemes(text, lambda x: k.tokenizer.phonemize(x, "en-us"))
    audio, sr = (k.create(ph, voice=voice, speed=0.95, is_phonemes=True) if ph
                 else k.create(text, voice=voice, speed=0.95, lang="en-us"))
    assert sr == SR
    # trim leading/trailing near-silence so gaps are consistent
    nz = np.where(np.abs(audio) > 0.01)[0]
    if len(nz):
        audio = audio[max(0, nz[0] - 600): nz[-1] + 1200]
    return audio.astype(np.float32)

lecnum = story.get("num")
chunks, t = [np.zeros(int(LEAD * SR), np.float32)], LEAD
out = {k2: v for k2, v in story.items() if k2 != "scenes"}
out["voice"] = voice
out["scenes"] = []
seen = set()
for si, sc in enumerate(story["scenes"]):
    seg = sc.get("seg")
    lec = sc.get("lec") or (f"L{lecnum} · Slide {sc['slide']}" if sc.get("slide") and seg in (None, "core")
                            else SEG_TAG.get(seg, f"L{lecnum}"))
    scene = {"lec": lec, "title": sc["title"], "img": sc.get("img"), "terms": sc.get("terms", [])}
    for extra in ("seg", "slide"):
        if sc.get(extra): scene[extra] = sc[extra]
    if scene["img"]:
        scene["img"] = os.path.splitext(scene["img"])[0] + ".jpg"
    scene["start"] = round(t, 2)
    # narrate the scene title first
    audio = speak(sc.get("title_say", sc["title"]).replace(":", "."))
    scene["tstart"] = round(t, 2)
    chunks.append(audio); t += len(audio) / SR
    scene["tend"] = round(t, 2)
    chunks.append(np.zeros(int(GAP_TITLE * SR), np.float32)); t += GAP_TITLE
    scene["lines"] = []
    lines = sc["lines"]
    for li, line in enumerate(lines):
        last = li == len(lines) - 1
        if isinstance(line, dict) and "pause" in line:
            dur = float(line["pause"])
            scene["lines"].append({"text": line.get("text", "Pause and answer."), "pause": dur,
                                   "start": round(t, 2), "end": round(t + dur, 2)})
            chunks.append(np.zeros(int(dur * SR), np.float32)); t += dur
            print(f"{si:2d}.{li} {t:6.1f}s  [pause {dur}s]", flush=True)
            continue
        show, say = (line, strip(line)) if isinstance(line, str) else line
        say = strip(say)
        audio = speak(say)
        start = t
        chunks.append(audio); t += len(audio) / SR
        entry = {"text": show, "start": round(start, 2), "end": round(t, 2)}
        if say != strip(show): entry["say"] = say   # spoken wording differs (used by check_pron)
        g = guides(show, seen)
        if g: entry["pron"] = g
        scene["lines"].append(entry)
        gap = GAP_SCENE if last else GAP_LINE
        chunks.append(np.zeros(int(gap * SR), np.float32)); t += gap
        print(f"{si:2d}.{li} {t:6.1f}s  {say}", flush=True)
    scene["end"] = round(t, 2)
    out["scenes"].append(scene)
out["duration"] = round(t, 2)

os.makedirs(out_dir, exist_ok=True)
wav = f"{out_dir}/{story['id']}.wav"
sf.write(wav, np.concatenate(chunks), SR)
mp3 = f"{out_dir}/{story['id']}.mp3"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-ac", "1", "-b:a", "64k", mp3], check=True)
out["audio"] = f"stories/{story['id']}.mp3"
json.dump(out, open(f"{out_dir}/{story['id']}.json", "w"), ensure_ascii=False, indent=1)
if not os.environ.get("KEEP_WAV"): os.remove(wav)
print("duration", round(t), "->", mp3)
