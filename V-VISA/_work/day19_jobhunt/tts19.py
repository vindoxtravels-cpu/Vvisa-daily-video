import json, base64, sys, urllib.request, os
here = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(here, '..', '..', 'elevenlabs.txt')).read()
key = raw.split('=', 1)[1].strip() if '=' in raw else raw.strip()
H = {"xi-api-key": key}
def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=60))
voices = get("https://api.elevenlabs.io/v1/voices")["voices"]
liam = [v for v in voices if v["name"].lower().startswith("liam")]
print("liam matches:", [(v["name"], v["voice_id"]) for v in liam][:5])
vid = liam[0]["voice_id"]
text = open(os.path.join(here, 'vo19.txt')).read().strip()
body = {"text": text, "model_id": "eleven_multilingual_v2",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "speed": 1.07}}
req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
    data=json.dumps(body).encode(), headers={**H, "Content-Type": "application/json"}, method="POST")
resp = json.load(urllib.request.urlopen(req, timeout=180))
open(os.path.join(here, 'vo19.mp3'), 'wb').write(base64.b64decode(resp["audio_base64"]))
json.dump(resp["alignment"], open(os.path.join(here, 'align19.json'), 'w'))
print("ok chars:", len(text), "end:", resp["alignment"]["character_end_times_seconds"][-1])
