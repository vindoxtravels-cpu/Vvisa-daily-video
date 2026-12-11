// Dumps audio/events.json: scene cuts, storyboard SFX cues (absolute times) and one soft tick per caption (headline) word.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { buildData } from '../frames/lib/data.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const d = buildData(ROOT);
// SFX synced to what happens on screen: [seconds into the scene, cue, repeats, gap]. Times come from frames/page/scenes.js + app.js (spring-in, counter ends, stamps, checks, coin drops).
const SYNC = {
  1: [[.3, 'pop'], [.55, 'pop'], [1.75, 'click']],
  2: [[.1, 'card-slide'], [.5, 'tick-run', 5, .26], [1.0, 'coin-drop'], [1.35, 'pop'], [1.8, 'ding']],
  3: [[.1, 'card-slide'], [.4, 'tick-run', 5, .26], [.5, 'type-tick', 3, .16], [.9, 'sweep'], [1.7, 'ding'], [2.2, 'pop'], [2.55, 'pop'], [3.35, 'stamp']],
  4: [[.1, 'pop'], [.24, 'pop'], [.38, 'pop'], [.55, 'pop'], [.8, 'type-tick', 8, .12], [1.9, 'ding']],
  5: [[.1, 'pop'], [.6, 'stamp-soft'], [1.3, 'sweep'], [1.95, 'unlock-click'], [2.1, 'ding']],
  6: [[.1, 'card-slide'], [.6, 'tick-run', 5, .3], [1.0, 'sweep'], [2.1, 'ding'], [3.4, 'pop']],
  7: [[.1, 'card-slide'], [.45, 'pop'], [.65, 'pop'], [.85, 'pop'], [1.0, 'type-tick', 5, .17], [1.7, 'type-tick', 5, .17], [2.4, 'type-tick', 5, .17], [2.2, 'pop'], [2.55, 'pop'], [2.9, 'pop'], [3.25, 'pop'], [3.65, 'pop'], [3.9, 'ding']],
  8: [[.1, 'card-slide'], [.5, 'type-tick', 6, .08], [1.0, 'sweep'], [2.6, 'stamp']],
  9: [[.1, 'card-slide'], [.5, 'pop'], [.8, 'pop'], [1.75, 'coin-drop'], [2.2, 'pop'], [2.3, 'coin-drop'], [2.85, 'coin-drop'], [3.4, 'coin-drop']],
  10: [[.1, 'pop'], [.24, 'pop'], [.38, 'pop'], [.9, 'pop'], [1.1, 'pop'], [1.8, 'sweep'], [3.0, 'sum-chime']],
  11: [[.75, 'stamp'], [.9, 'pop'], [1.15, 'pop'], [1.4, 'pop'], [1.65, 'ding']],
  12: [[.1, 'pop'], [.55, 'pop'], [1.0, 'bubble-pop'], [1.3, 'pop'], [1.8, 'click']],
};
const ev = {
  total: d.meta.total_seconds, timing: d.meta.wordSource,
  cuts: d.scenes.slice(0, -1).map((s) => ({ scene: s.id, t: s.end })),
  sfx: d.scenes.flatMap((s) => (SYNC[s.id] || []).filter(([at]) => at < s.end - s.start - 0.15).map(([at, cue, rep, gap]) => ({ scene: s.id, t: +(s.start + at).toFixed(3), cue, ...(rep ? { rep, gap } : {}) }))),
  ticks: d.scenes.flatMap((s) => s.headlineTimes.map((t) => ({ scene: s.id, t }))),
  intensity: d.scenes.map((s) => ({ scene: s.id, start: s.start, end: s.end, level: s.music_intensity })),
  scene_starts: d.scenes.map((s) => ({ scene: s.id, t: s.start })),
};
fs.writeFileSync(path.join(ROOT, 'audio/events.json'), JSON.stringify(ev, null, 1));
console.log('events:', ev.cuts.length, 'cuts,', ev.sfx.length, 'sfx cues,', ev.ticks.length, 'word ticks; timing source =', ev.timing);
