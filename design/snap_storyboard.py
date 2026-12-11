#!/usr/bin/env python3
"""Snap scene boundaries in design/storyboard.json to sentence ends found in whisper word timestamps.
Usage: python3 -I design/snap_storyboard.py [audio/voice.json] [--out design/storyboard.json]
Needs whisper JSON with segments[].words[] ({word,start,end}) from `--word_timestamps True`."""
import json, re, sys, pathlib
HERE = pathlib.Path(__file__).parent
voice = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else HERE.parent / "audio" / "voice.json"
dest = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else HERE / "storyboard.json"
TAIL = 0.6            # seconds of air after the last word
NUMW = set("zero one two three four five six seven eight nine ten twenty thirty forty fifty sixty seventy eighty ninety hundred thousand dollars dollar".split())
norm = lambda w: re.sub(r"[^a-z']", "", w.lower()).replace("enrolment", "enrollment").rstrip("s") if len(w) > 4 else re.sub(r"[^a-z']", "", w.lower())

v = json.loads(voice.read_text())
allw = [dict(w=norm(w["word"]), raw=w["word"].strip(), start=w["start"], end=w["end"]) for s in v["segments"] for w in s.get("words", [])]
words = [x for x in allw if x["w"] and x["w"] not in NUMW]   # digit tokens ("$2,500") normalise to "" and are dropped for matching
def with_numbers(j):   # extend a match end over a following digit token, e.g. "...starts from $2,500."
    k = allw.index(words[j]) + 1
    while k < len(allw) and not allw[k]["w"]: k += 1
    return allw[k - 1] if k - 1 > allw.index(words[j]) else words[j]
assert words, "no word timestamps in voice.json (run whisper with --word_timestamps True)"
sb = json.loads((HERE / "storyboard.json").read_text())
sc = sb["scenes"]

def tail_tokens(text, n=3):
    t = [norm(x) for x in re.split(r"[\s\-]+", text)]
    t = [x for x in t if x and x not in NUMW]               # spoken numbers are words in the script, digits in whisper: skip numeric whisper tokens when matching
    return t[-n:]

ptr, ends = 0, []
for i, s in enumerate(sc):
    want = tail_tokens(s["voiceover"])
    found = None
    for j in range(ptr, len(words)):
        if i == len(sc) - 1:                       # last scene: end of audio
            found = len(words) - 1; break
        window = [x["w"] for x in words[j:j + len(want)]]
        if window == want or (len(want) > 1 and window[-1:] == want[-1:] and window[:-1] and sum(a == b for a, b in zip(window, want)) >= len(want) - 1):
            found = j + len(want) - 1; break
    if found is None:
        sys.exit(f"scene {s['id']}: could not find end words {want} after word {ptr}; check voice.json vs script_final.txt")
    ends.append(found); ptr = found + 1

prev_end = 0.0
for i, (s, j) in enumerate(zip(sc, ends)):
    last = with_numbers(j)
    nxt = [x for x in words if x["start"] >= last["end"]][:1]
    if i == len(sc) - 1:
        end = round(last["end"] + TAIL, 2)
    else:
        ns = nxt[0]["start"] if nxt else last["end"] + 1
        end = round(min(last["end"] + 0.12, (last["end"] + ns) / 2) if ns > last["end"] else last["end"], 2)
    s.update(start=round(prev_end, 2), end=end, duration=round(end - prev_end, 2), timing="snapped to word timestamps",
             sentence_last_word=dict(word=last["raw"], end=round(last["end"], 2)))
    s["transition_out"]["centred_on"] = end
    prev_end = end
sb["meta"]["total_seconds"] = sc[-1]["end"]
sb["meta"]["timing_source"] = f"snapped to {voice.name}"
dest.write_text(json.dumps(sb, indent=2, ensure_ascii=False))
for s in sc: print(s["id"], s["start"], s["end"], s["duration"])
