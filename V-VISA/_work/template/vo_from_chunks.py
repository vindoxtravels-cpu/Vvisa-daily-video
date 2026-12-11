# usage: python3 vo.py <build_dir> <dayNN>   (build_dir has chunks_est.py with CH list)
import json, os, sys, re, base64, subprocess, urllib.request
d, day = sys.argv[1], sys.argv[2]
SP = 1.07
src = open(os.path.join(d, 'chunks_est.py')).read()
m = re.search(r'^CH=\[.*?^\]', src, re.S | re.M)
ns = {}; exec(m.group(0), ns); CH = ns['CH']
text = ' '.join(c[0] for c in CH)
al = os.path.join(d, 'align.json')
if not os.path.exists(al):
    key = re.findall(r'[A-Za-z0-9_]{20,}', open('/mnt/user-data/uploads/V-VISA/elevenlabs.txt').read())[-1]
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.2}}).encode()
    req = urllib.request.Request('https://api.elevenlabs.io/v1/text-to-speech/TX3LPaxmHKxFdv7VOQHJ/with-timestamps',
        data=body, headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    open(os.path.join(d, f'{day}_vo_raw.mp3'), 'wb').write(base64.b64decode(r['audio_base64']))
    json.dump(r['alignment'], open(al, 'w'))
    print('chars', len(text))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, f'{day}_vo_raw.mp3'), '-af', f'atempo={SP}',
                '-b:a', '192k', os.path.join(d, f'{day}_vo.mp3')], check=True)
A = json.load(open(al)); C = A['characters']; S = A['character_start_times_seconds']; E = A['character_end_times_seconds']
tts = ''.join(C); pos = 0; out = []
for t, disp_t, av in CH:
    i = tts.index(t, pos); j = i + len(t) - 1; pos = j + 1
    disp = [w for w in disp_t.replace('|', ' ').split()]
    n = len(disp); wt = []
    for k in range(n):
        ci = i + int(round(k / n * len(t)))
        while ci < j and tts[ci] == ' ': ci += 1
        wt.append(round(S[ci] / SP, 3))
    out.append(dict(text=disp_t, ks=round(S[i] / SP, 3), ke=round(E[j] / SP, 3), wt=wt, av=av))
open(os.path.join(d, 'words.js'), 'w').write('window.CH=' + json.dumps(out) + ';')
print('vo end', round(E[-1] / SP, 2), 'chunks', len(out))
