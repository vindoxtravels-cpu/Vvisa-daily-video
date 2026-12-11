# V-Visa reels: where the background score and SFX come from

Nothing is downloaded or licensed. The music and SFX are generated from code:

- Generator: V-VISA/_work/template/synth.py (Python 3 + numpy + scipy)
- Input: one timeline JSON per day (V-VISA/_work/template/dayNN_timeline.json)
- Command: python3 synth.py dayNN_timeline.json dayNN_background_score.wav dayNN_sfx.wav
- Mix with the voice: bash V-VISA/_work/template/mix.sh silent.mp4 music.wav sfx.wav voice.mp3 out.mp4 <duration>

## Timeline JSON (times in seconds of the final video, 3 s opener included)
{
  "dur": 69.6,                       # total video length
  "anchor": 3.0,                     # a musical downbeat lands here (end of DAY NN opener)
  "sections": [[0,"break"],[3.0,"half"],[12.9,"full"],[55.25,"half"],[62.3,"outro"],[68.4,"end"]],
  "sfx": [[0.6,"whoosh"],[3.3,"pop"],[11.05,"stamp"], ...],
  "music_fx": [[12.9,"riser"],[12.9,"impact"],[34.2,"riser_short"]]
}
Section names: intro, break, half, light, full, outro, end.
SFX names: whoosh, pop, card, stamp, ding, ding2, tick, coin, type, plane, buzz.
music_fx names: riser (2 s build-up ending at t), riser_short (1 s), impact (boom at t).

Music: 112 BPM, chords Am-F-C-G, synthesized kick, clap, hi-hats, bass, pad chords and pluck arpeggio.
Fixed random seed, so the same timeline always gives the same audio.

## Files in this folder
- day01_*  : Day 1 (study visa basics), from _work/music.flac + sfx.flac
- day02_*  : Day 2, regenerated from _work/template/day2_timeline.json
- day03    : not available separately (no timeline was saved; the music only exists mixed inside study-visa-day3.mp4)
- day04_*  : Day 4 scheduled-run version (study-visa-day04.mp4), from day4_timeline.json
- day04-ownvoice_* : Day 4 own-voice version (study-visa-day4.mp4), from _work/day4/timeline.json
- day05_*  : from _work/template/day5_timeline.json
