#!/usr/bin/env python3
"""Apply au8/audio/boundaries.json to au8/design/storyboard.json and build au8/audio/voice.wav (processed dub + LEAD s lead-in + TAIL s tail, 48 kHz mono).
Run after align_au8.py:  python3 -I au8/retime_au8.py"""
import json, pathlib, subprocess
R = pathlib.Path(__file__).resolve().parent; TAIL = 1.4
b = json.load(open(R / 'audio/boundaries.json')); LEAD = b['lead']
sb = json.load(open(R / 'design/storyboard.json')); sc = sb['scenes']
cuts = [0.0] + list(b['ends']) + [round(b['voice_end'] + TAIL, 2)]
assert len(cuts) == len(sc) + 1, (len(cuts), len(sc))
for i, s in enumerate(sc):
    s.update(start=cuts[i], end=cuts[i + 1], duration=round(cuts[i + 1] - cuts[i], 2), timing='aligned to the dub (word-level)')
sb['meta']['total_seconds'] = cuts[-1]; sb['meta']['timing_source'] = 'au8/audio/voice.json (script words aligned to the dub)'
(R / 'design/storyboard.json').write_text(json.dumps(sb, indent=1, ensure_ascii=False))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(R / 'audio/voice_proc.wav'), '-af', f'adelay={int(LEAD*1000)}:all=1,apad=pad_dur={TAIL}', '-ar', '48000', '-ac', '1', '-c:a', 'pcm_s16le', str(R / 'audio/voice.wav')], check=True)
d = [s['duration'] for s in sc]; print('total', cuts[-1], 'scenes', len(sc), 'min/avg/max', min(d), round(sum(d) / len(d), 2), max(d))
print('scenes > 7 s:', [(s['id'], s['duration']) for s in sc if s['duration'] > 7], '| < 2 s:', [(s['id'], s['duration']) for s in sc if s['duration'] < 2])
