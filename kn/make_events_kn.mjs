// kn/audio/events.json from kn/design/storyboard.json: cuts, per-scene sfx cues (sc.sfx, seconds into scene), one soft tick per headline word.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { buildData } from '../frames/lib/data.mjs';
const KN = path.resolve(path.dirname(fileURLToPath(import.meta.url)));
const d = buildData(KN);
const ev = {
  total: d.meta.total_seconds, timing: d.meta.wordSource,
  cuts: d.scenes.slice(0, -1).map((s) => ({ scene: s.id, t: s.end })),
  sfx: d.scenes.flatMap((s) => (s.sfx || []).filter((c) => c.at < s.end - s.start - 0.15).map((c) => ({ scene: s.id, t: +(s.start + c.at).toFixed(3), cue: c.cue }))),
  ticks: d.scenes.flatMap((s) => s.headlineTimes.map((t) => ({ scene: s.id, t }))),
  intensity: d.scenes.map((s) => ({ scene: s.id, start: s.start, end: s.end, level: s.music_intensity })),
  scene_starts: d.scenes.map((s) => ({ scene: s.id, t: s.start })),
};
fs.mkdirSync(path.join(KN, 'audio'), { recursive: true });
fs.writeFileSync(path.join(KN, 'audio/events.json'), JSON.stringify(ev, null, 1));
console.log('events:', ev.cuts.length, 'cuts,', ev.sfx.length, 'sfx cues,', ev.ticks.length, 'word ticks; timing =', ev.timing);
