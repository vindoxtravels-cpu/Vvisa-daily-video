# Day 5 approved template (proof-of-funds sample, Kannada voice, English captions)

Approved by the user on 2026-11-05 as the visual style for daily reels from now on.
Files: _work/template/day5_template.html (page with seek(t)), _work/template/day5_timeline.json (music/sfx timeline example).

How to reuse for a new day:
- Copy to _work/dayNN/index.html. It loads avatars from av/ (copy Avatars_clean PNGs used: s04 s09 s12 s13 s16 s20 s23 headache think thumbs) and logo.png (Logo/vvisa-logo-v2.png).
- Caption text is the CHUNKS array (text with | for line break and *word* for hero word, plus pause). Replace with the new script's chunks (about 15 chunks).
- Timing: CS/CE come from KS/KE (raw voice start/end seconds of each chunk) and SP (speed). Set KS/KE from the real voice (word timestamps or silence detection), SP=1 unless the voice is sped up. CS = VO + KS/SP (VO=3.0 opener). DUR = last CE + 1.2.
- PLAN lists scene boundaries by chunk index; scenes (hook coin stacks, document scan, spike chart, safe dial, step bar, typewriter URL, balance scale, phone DM CTA) must be swapped for the new topic's props from VISUAL_LIBRARY.md. Keep: pixel-wipe background, hero-word flash captions, opener odometer, step bar, progress bar, logo badge, avatar timeline, CTA scene.
- Render with render.js in 4 parts, concat, synth.py music/sfx from a shifted timeline, mix.sh. Final length 45-60 s.
