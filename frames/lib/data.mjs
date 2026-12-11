// Builds the data the page needs: storyboard, per-scene word timings, per-frame mouth shapes.
import fs from 'node:fs';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

export const FPS = 30;
const norm = (w) => w.toLowerCase().replace(/[^a-z0-9']/g, '');

// ---------- word timings ----------
export function sceneWords(scene, voiceWords) {
  if (voiceWords) {   // real whisper words that start inside the scene
    const w = voiceWords.filter((x) => x.start >= scene.start - 0.05 && x.start < scene.end);
    if (w.length) return { source: 'whisper', words: w.map((x) => ({ w: x.word.trim(), start: x.start, end: x.end })) };
  }
  // estimated: spread the voiceover over the scene (leave ~0.25 s gap at the end)
  const toks = scene.voiceover.split(/\s+/).filter(Boolean);
  const span = Math.max(0.5, scene.end - scene.start - 0.3);
  const wt = toks.map((t) => t.replace(/[^A-Za-z0-9]/g, '').length + 2 + (/[.,?!]$/.test(t) ? 2 : 0));
  const sum = wt.reduce((a, b) => a + b, 0);
  let t = scene.start; const out = [];
  toks.forEach((tok, i) => { const d = span * wt[i] / sum; out.push({ w: tok, start: +t.toFixed(3), end: +(t + d * 0.92).toFixed(3) }); t += d; });
  return { source: 'estimated', words: out };
}

// headline word -> reveal time (match to spoken words, interpolate the rest)
export function headlineTimes(scene, words) {
  const heads = scene.headline.split(/\s+/);
  const spoken = words.map((x) => norm(x.w.replace(/-/g, '')));
  let ptr = 0; const times = heads.map(() => null);
  heads.forEach((h, i) => {
    const hn = norm(h);
    for (let j = ptr; j < spoken.length; j++) if (spoken[j] === hn || (hn.length > 3 && spoken[j].startsWith(hn.slice(0, 4)) && hn.startsWith(spoken[j].slice(0, 4)))) { times[i] = words[j].start; ptr = j + 1; break; }
  });
  const fallbackStart = scene.start + 0.15, fallbackSpan = Math.min(2.4, (scene.end - scene.start) * 0.55);
  for (let i = 0; i < times.length; i++) if (times[i] == null) {
    let a = i - 1; while (a >= 0 && times[a] == null) a--;
    let b = i + 1; while (b < times.length && times[b] == null) b++;
    if (a >= 0 && b < times.length) times[i] = times[a] + (times[b] - times[a]) * (i - a) / (b - a);
    else if (a >= 0) times[i] = times[a] + 0.35 * (i - a);
    else if (b < times.length) times[i] = Math.max(scene.start + 0.1, times[b] - 0.35 * (b - i));
    else times[i] = fallbackStart + fallbackSpan * i / Math.max(1, times.length - 1);
  }
  // never leave the headline empty/incomplete: word i is on screen by start + 0.3 + 0.4*i (spoken time only makes it earlier)
  for (let i = 0; i < times.length; i++) times[i] = Math.min(times[i], scene.start + 0.3 + 0.4 * i);
  for (let i = 1; i < times.length; i++) times[i] = Math.max(times[i], times[i - 1] + 0.08);   // monotonic
  return times.map((x) => +x.toFixed(3));
}

// ---------- mouth ----------
function envelopeFromWav(wavPath, nFrames) {
  const r = spawnSync('ffmpeg', ['-v', 'error', '-i', wavPath, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], { maxBuffer: 1 << 30 });
  if (r.status !== 0) throw new Error('ffmpeg could not read ' + wavPath);
  const s = new Float32Array(r.stdout.buffer, r.stdout.byteOffset, Math.floor(r.stdout.length / 4));
  const hop = 16000 / FPS, env = new Float32Array(nFrames);
  for (let f = 0; f < nFrames; f++) {
    let a = Math.floor(f * hop), b = Math.min(s.length, Math.floor((f + 1) * hop)), acc = 0;
    for (let i = a; i < b; i++) acc += s[i] * s[i];
    env[f] = b > a ? Math.sqrt(acc / (b - a)) : 0;
  }
  const sorted = Float32Array.from(env).sort(); const p95 = sorted[Math.floor(sorted.length * 0.95)] || 1;
  return env.map((v) => Math.min(1, v / p95));
}
function envelopeFromWords(allWords, nFrames) {   // placeholder: one half-sine pulse per estimated syllable
  const env = new Float32Array(nFrames);
  for (const w of allWords) {
    const syl = Math.max(1, (w.w.toLowerCase().match(/[aeiouy]+/g) || []).length);
    const d = (w.end - w.start) / syl;
    for (let k = 0; k < syl; k++) for (let f = Math.floor((w.start + k * d) * FPS); f <= Math.ceil((w.start + (k + 1) * d) * FPS) && f < nFrames; f++) {
      const x = (f / FPS - (w.start + k * d)) / d; if (x >= 0 && x <= 1) env[f] = Math.max(env[f], Math.sin(Math.PI * x) * (0.5 + 0.45 * ((k + w.w.length) % 3) / 2));
    }
  }
  return env;
}
// openness -> shape. mid levels alternate ee/oh per syllable so the mouth does not freeze on one shape.
export function envelopeToShapes(env) {
  const sm = new Float32Array(env.length); let v = 0;
  for (let i = 0; i < env.length; i++) { v += (env[i] > v ? 0.6 : 0.3) * (env[i] - v); sm[i] = v; }   // fast attack, slower release
  const shapes = []; let syl = 0, inSyl = false;
  for (let i = 0; i < sm.length; i++) {
    const x = sm[i];
    if (x < 0.07) { shapes.push('rest'); inSyl = false; continue; }
    if (!inSyl) { syl++; inSyl = true; }
    if (x > 0.6) shapes.push("ah");
    else if (x > 0.22) shapes.push(syl % 3 === 0 ? 'oh' : 'ee');
    else shapes.push('mbp');     // barely open: closed lips
  }
  return shapes;
}

export function buildData(root, { audio } = {}) {
  const sb = JSON.parse(fs.readFileSync(path.join(root, 'design/storyboard.json'), 'utf8'));
  const vj = path.join(root, 'audio/voice.json');
  const voiceWords = fs.existsSync(vj) ? JSON.parse(fs.readFileSync(vj, 'utf8')).segments.flatMap((s) => s.words || []) : null;
  const total = sb.meta.total_seconds, nFrames = Math.ceil(total * FPS) + 1;
  const scenes = sb.scenes.map((sc) => {
    const sw = sceneWords(sc, voiceWords);
    return { ...sc, words: sw.words, wordSource: sw.source, headlineTimes: headlineTimes(sc, sw.words) };
  });
  const wav = audio || path.join(root, 'audio/voice.wav');
  let env, mouthSource;
  if (fs.existsSync(wav)) { env = envelopeFromWav(wav, nFrames); mouthSource = 'loudness of ' + path.relative(root, wav); }
  else { env = envelopeFromWords(scenes.flatMap((s) => s.words), nFrames); mouthSource = 'PLACEHOLDER from estimated word timings (audio/voice.wav missing)'; }
  return { meta: { ...sb.meta, mouthSource, wordSource: scenes[0].wordSource }, scenes, mouth: envelopeToShapes(env), mouthEnv: Array.from(env, (x) => +x.toFixed(3)) };
}
