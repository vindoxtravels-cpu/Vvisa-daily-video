// au8/audio/events.json from au8/design/storyboard.json: cuts, template-driven SFX cues (timed to the same reveal schedule the scenes use), word ticks.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
import { buildData } from '../frames/lib/data.mjs';
const AU = path.resolve(path.dirname(fileURLToPath(import.meta.url)));
const d = buildData(AU);
const rv = (i, n, dur) => .7 + i * Math.max(.5, (dur * .75 - .7) / Math.max(1, n));
const nItems = (s) => { const p = s.p; return (p.items || p.nodes || p.rows || p.options || p.labels || p.docs || []).length || 3; };
function cues(s) {
  const dur = s.end - s.start, p = s.p, t = s.template, c = [[.08, 'card-slide']], n = nItems(s);
  const list = (cue = 'pop') => { for (let i = 0; i < n; i++) c.push([rv(i, n, dur) + .12, cue]); };
  switch (t) {
    case 'checklist': list(); break;
    case 'flow': case 'steps': case 'tiles': case 'countries': case 'cards': case 'poll': case 'form': list(); if (t === 'steps' || t === 'flow') c.push([rv(n - 1, n, dur) + .7, 'ding']); break;
    case 'bars': list(); c.push([rv(n - 1, n, dur) + .9, 'ding']); break;
    case 'stamp': for (let i = 0; i < (p.items || []).length; i++) c.push([rv(i, p.items.length, dur) + .1, 'pop']); c.push([rv((p.items || []).length, (p.items || []).length, dur) - .05, 'stamp']); break;
    case 'stat': if (p.text) { c.push([.4, 'stamp-soft']); } else { c.push([.45, 'tick-run', 5, .26]); c.push([1.75, 'ding']); } c.push([.95, 'pop']); break;
    case 'gauge': c.push([.7, 'sweep'], [1.7, 'ding']); break;
    case 'scale': c.push([.5, 'pop'], [.85, 'pop'], [1.3, 'stamp-soft'], [2.0, 'ding']); break;
    case 'quote': c.push([.5, 'type-tick', Math.min(8, (p.text || '').split(' ').length), .13]); break;
    case 'bigword': { const ts = p.fast ? 1.0 : Math.min(dur * .38, 3.2); c.push([ts, 'sweep'], [ts + .15, 'stamp-soft']); break; }
    case 'compare': c.push([.6, 'pop'], [1.25, 'stamp'], [2.7, 'pop']); break;
    case 'oldnew': c.push([.6, 'pop'], [1.2, 'sweep'], [2.0, 'stamp']); break;
    case 'question': c.push([.35, 'pop'], [.75, 'pop'], [1.55, 'pop']); break;
    case 'target': c.push([.6, 'sweep'], [1.25, 'stamp-soft'], [1.6, 'ding']); break;
    case 'cta': c.push([.55, 'bubble-pop'], [1.25, 'ding'], [1.7, 'pop']); break;
    case 'docs': c.push([.55, 'pop'], [1.0, 'pop'], [1.45, 'pop'], [1.7, 'ding']); break;
    case 'equation': c.push([.75, 'pop'], [1.75, 'pop'], [2.75, 'pop'], [3.05, 'ding']); break;
    case 'paths': c.push([.9, 'sweep'], [2.1, 'ding'], [2.5, 'sweep'], [3.8, 'stamp-soft']); break;
    case 'progress': c.push([.9, 'sweep'], [2.1, 'ding']); break;
    case 'calendar': c.push([.9, 'pop'], [1.3, 'click'], [2.0, 'pop']); break;
    case 'timeline': c.push([.9, 'tick-run', 6, .25]); break;
    default: c.push([.7, 'pop']);
  }
  return c;
}
const ev = {
  total: d.meta.total_seconds, timing: d.meta.timing_source,
  cuts: d.scenes.slice(0, -1).map((s) => ({ scene: s.id, t: s.end })),
  sfx: d.scenes.flatMap((s) => cues(s).filter(([at]) => at < s.end - s.start - 0.2).map(([at, cue, rep, gap]) => ({ scene: s.id, t: +(s.start + at).toFixed(3), cue, ...(rep ? { rep, gap } : {}) }))),
  ticks: d.scenes.flatMap((s) => s.headlineTimes.map((t) => ({ scene: s.id, t }))),
  intensity: d.scenes.map((s, i) => ({ scene: s.id, start: s.start, end: s.end, level: i > d.scenes.length - 3 ? 5 : 4 })),
  scene_starts: d.scenes.map((s) => ({ scene: s.id, t: s.start })),
};
fs.mkdirSync(path.join(AU, 'audio'), { recursive: true });
fs.writeFileSync(path.join(AU, 'audio/events.json'), JSON.stringify(ev, null, 1));
console.log('events:', ev.cuts.length, 'cuts,', ev.sfx.length, 'sfx cues,', ev.ticks.length, 'word ticks; timing =', ev.timing);
