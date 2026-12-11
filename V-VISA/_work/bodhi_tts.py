#!/usr/bin/env python3
"""Generate Kannada (or other Indian language) voiceover with Bodhi TTS.

Usage (run in Terminal, from the V-VISA folder):
  python3 _work/bodhi_tts.py _work/kn/sample_day05_kn.txt --voices basava shivanna mahadevi
  python3 _work/bodhi_tts.py Script/day05_kn.txt --voice basava --out Audio/day05_vo_kn.wav

Reads the key from API's/Bodhi_apli.env (line: BODHI_API_KEY=...). The key is never printed.
Only the Python standard library is used.
"""
import argparse, json, os, re, struct, sys, urllib.request, urllib.error, wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # V-VISA folder (this file lives in V-VISA/_work)
KEY_FILES = [os.path.join(ROOT, "API's", "Bodhi_apli.env"), os.path.join(ROOT, ".env")]
URL = "https://tts.navana.ai/tts/bytes"

def read_key():
    for path in KEY_FILES:
        if not os.path.isfile(path):
            continue
        for line in open(path, encoding="utf-8", errors="ignore"):
            m = re.match(r"\s*(?:export\s+)?BODHI_API_KEY\s*=\s*(.*)", line)
            if m:
                v = m.group(1).strip().strip("'\"").strip()
                if v:
                    return v
    sys.exit("Could not find BODHI_API_KEY in API's/Bodhi_apli.env or .env")

def synth(text, key, lang, voice, speed, url):
    body = {"text": text, "lang": lang, "output_format": "24000:pcm16"}
    if voice: body["voice"] = voice
    if speed: body["speed"] = speed
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-API-Key": key, "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
            h = r.headers
            return raw, int(h.get("X-Sample-Rate", "24000")), h.get("X-Encoding", "pcm16"), h.get("X-Audio-Duration-Ms"), h.get("X-Request-Id")
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "ignore")[:400]
        hint = {401: "key not accepted (wrong, revoked, out of credit or missing scope)",
                400: "request problem - the message names the field", 502: "Bodhi backend failed, try again"}.get(e.code, "")
        sys.exit(f"HTTP {e.code} {hint}\n{msg}\nrequest id: {e.headers.get('X-Request-Id')}")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach {url}: {e.reason}\n(If this is a 403 from a proxy, the domain is blocked on this network.)")

def write_wav(path, raw, rate, enc):
    if enc != "pcm16":
        sys.exit(f"Unexpected encoding {enc}; expected pcm16")
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(raw)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("textfile", help="UTF-8 text file with the Kannada voiceover (max 10,000 characters)")
    ap.add_argument("--lang", default="kn")
    ap.add_argument("--voice", default=None, help="one voice id, e.g. basava")
    ap.add_argument("--voices", nargs="+", help="several voice ids to compare; one file per voice")
    ap.add_argument("--speed", type=float, default=None, help="0.25 to 4.0 (omit to use the voice's own pace)")
    ap.add_argument("--out", default=None, help="output .wav path (single voice only)")
    ap.add_argument("--outdir", default=os.path.join(ROOT, "Audio"))
    ap.add_argument("--url", default=URL)
    a = ap.parse_args()

    text = open(a.textfile, encoding="utf-8").read().strip()
    text = re.sub(r"^\s*#.*$", "", text, flags=re.M).strip()   # lines starting with # are notes
    if not text: sys.exit("Text file is empty")
    if len(text) > 10000: sys.exit(f"Text is {len(text)} characters; the limit is 10,000")
    key = read_key()
    voices = a.voices or [a.voice]
    base = os.path.splitext(os.path.basename(a.textfile))[0]
    print(f"{len(text)} characters, language {a.lang}, voices: {', '.join(v or 'default' for v in voices)}")
    for v in voices:
        out = a.out if (a.out and len(voices) == 1) else os.path.join(a.outdir, f"{base}_{v or 'default'}.wav")
        raw, rate, enc, dur, rid = synth(text, key, a.lang, v, a.speed, a.url)
        write_wav(out, raw, rate, enc)
        secs = len(raw) / 2 / rate
        print(f"saved {out}  ({secs:.1f} s, request {rid})")

if __name__ == "__main__":
    main()
