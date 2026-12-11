#!/usr/bin/env python3
"""Apply kn/audio/boundaries.json to kn/design/storyboard.json and build kn/audio/voice.wav (dub + LEAD s of lead-in, 48 kHz mono, original level).
Run after kn/align_kn.py:  python3 -I kn/retime_kn.py"""
import json, pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent; LEAD, TAIL = 0.3, 1.2
b = json.load(open(R / 'audio/boundaries.json')); sb = json.load(open(R / 'design/storyboard.json')); sc = sb['scenes']
cuts = [0.0] + [round(e + LEAD, 2) for e in b['ends']] + [round(b['voice_end'] + LEAD + TAIL, 2)]
assert len(cuts) == len(sc) + 1
for i, s in enumerate(sc):
    s.update(start=cuts[i], end=cuts[i + 1], duration=round(cuts[i + 1] - cuts[i], 2), timing='from the Kannada dub (silence-aligned)')
    s['transition_out']['centred_on'] = cuts[i + 1]
sb['meta']['total_seconds'] = cuts[-1]; sb['meta']['timing_source'] = 'kn/audio/dub_original.mp3 (silence-aligned boundaries)'
(R / 'design/storyboard.json').write_text(json.dumps(sb, indent=1, ensure_ascii=False))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(R / 'audio/dub_original.mp3'), '-af', f'adelay={int(LEAD*1000)}:all=1,apad=pad_dur={TAIL}', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', str(R / 'audio/voice.wav')], check=True)
print('total', cuts[-1]); [print(s['id'], s['start'], s['end'], s['duration']) for s in sc]
