#!/usr/bin/env python3
"""Set storyboard scene boundaries from audio/voice_timeline.json (exact line placement from audio/make_voice.py).
Cut between two scenes = middle of the gap between the lines. Usage: python3 -I design/set_timeline.py"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
tl = json.loads((R / 'audio/voice_timeline.json').read_text()); L = tl['lines']
sb = json.loads((R / 'design/storyboard.json').read_text()); sc = sb['scenes']
assert len(L) == len(sc)
cuts = [0.0] + [round((L[i - 1]['end'] + L[i]['start']) / 2, 2) for i in range(1, len(L))] + [round(tl['total'], 2)]
for i, s in enumerate(sc):
    a, b = cuts[i], cuts[i + 1]
    s.update(start=a, end=b, duration=round(b - a, 2), timing='from voice_timeline.json (' + tl['voice'] + ')',
             sentence_last_word=dict(word=L[i]['text'].split()[-1], end=L[i]['end']))
    s['transition_out']['centred_on'] = b
sb['meta']['total_seconds'] = sc[-1]['end']; sb['meta']['timing_source'] = 'voice_timeline.json'
(R / 'design/storyboard.json').write_text(json.dumps(sb, indent=2, ensure_ascii=False))
for s in sc: print(s['id'], s['start'], s['end'], s['duration'])
