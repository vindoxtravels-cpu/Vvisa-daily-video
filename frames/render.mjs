#!/usr/bin/env node
// Lightweight frame renderer: headless Chrome driven over CDP (no npm deps) -> ffmpeg.
// Usage: node frames/render.mjs --scenes 1-2 --out clips/test.mp4 [--workers 4] [--audio audio/voice.wav] [--png] [--still 2.5]
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { spawn } from 'node:child_process'; import { fileURLToPath } from 'node:url';
import { buildData, FPS } from './lib/data.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '..');
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i < 0 ? d : (process.argv[i + 1]?.startsWith('--') || process.argv[i + 1] == null ? true : process.argv[i + 1]); };
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const workers = +arg('workers', 4), outFile = path.resolve(ROOT, arg('out', 'clips/test.mp4')), fmt = arg('png', false) ? 'png' : 'jpeg';
const log = (...a) => console.log(...a);

// 1. data
const PROJ = path.resolve(ROOT, arg('root', '.'));
const data = buildData(PROJ, { audio: arg('audio', null) && path.resolve(ROOT, arg('audio')) });
fs.mkdirSync(path.join(HERE, 'build'), { recursive: true });
fs.writeFileSync(path.join(HERE, 'build/data.js'), 'window.DATA=' + JSON.stringify(data) + ';');
log(`data: words=${data.meta.wordSource}, mouth=${data.meta.mouthSource}`);

// 2. frame plan
const [s0, s1] = String(arg('scenes', '1-2')).split('-').map(Number); const last = s1 || s0;
const sel = data.scenes.filter((s) => s.id >= s0 && s.id <= last);
const frameOf = (t) => Math.round(t * FPS);
const plan = sel.map((s) => ({ id: s.id, from: frameOf(s.start), to: frameOf(s.end) }));   // [from,to)
if (arg('still', null)) { plan.length = 0; plan.push({ id: 0, from: frameOf(+arg('still')), to: frameOf(+arg('still')) + 1 }); }

// 3. chrome
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'vv-chrome-')), port = 9300 + Math.floor(Math.random() * 500);
const chrome = spawn(CHROME, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${tmp}`, '--window-size=1920,1080', '--hide-scrollbars',
  '--allow-file-access-from-files', '--force-device-scale-factor=1', '--no-first-run', '--disable-background-timer-throttling', '--disable-renderer-backgrounding',
  '--disable-backgrounding-occluded-windows', '--force-color-profile=srgb', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function waitChrome() { for (let i = 0; i < 100; i++) { try { return await (await fetch(`http://127.0.0.1:${port}/json/version`)).json(); } catch { await sleep(100); } } throw new Error('Chrome did not start'); }
class Page {
  constructor(ws) { this.ws = ws; this.id = 0; this.pending = new Map(); ws.onmessage = (m) => { const d = JSON.parse(m.data); if (d.id && this.pending.has(d.id)) { const { res, rej } = this.pending.get(d.id); this.pending.delete(d.id); d.error ? rej(new Error(JSON.stringify(d.error))) : res(d.result); } }; }
  send(method, params = {}) { return new Promise((res, rej) => { const id = ++this.id; this.pending.set(id, { res, rej }); this.ws.send(JSON.stringify({ id, method, params })); }); }
  async eval(expr, awaitPromise = false) { const r = await this.send('Runtime.evaluate', { expression: expr, awaitPromise, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || 'eval error'); return r.result.value; }
}
let browser;
async function newPage() {
  // each worker gets its own window so none is a hidden background tab (hidden tabs stall captureScreenshot)
  const { targetId } = await browser.send('Target.createTarget', { url: 'about:blank', newWindow: true, width: 1920, height: 1080 });
  const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  const t = list.find((x) => x.id === targetId);
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((r) => (ws.onopen = r));
  const p = new Page(ws);
  await p.send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  await p.send('Emulation.setFocusEmulationEnabled', { enabled: true }); await p.send('Page.enable'); await p.send('Page.navigate', { url: 'file://' + path.join(HERE, 'page/' + arg('page', 'index.html')) });
  for (let i = 0; i < 100; i++) { if (await p.eval('typeof window.__ready').catch(() => '') === 'object') break; await sleep(100); }
  await p.eval('window.__ready', true);
  return p;
}
async function grab(p, f) {
  await p.eval(`window.__render(${(f / FPS).toFixed(5)})`);
  const r = await p.send('Page.captureScreenshot', fmt === 'png' ? { format: 'png' } : { format: 'jpeg', quality: 95, optimizeForSpeed: true });
  return Buffer.from(r.data, 'base64');
}

const ver = await waitChrome();
browser = new Page(new WebSocket(ver.webSocketDebuggerUrl)); await new Promise((r) => (browser.ws.onopen = r));
const pages = await Promise.all(Array.from({ length: workers }, newPage));
fs.mkdirSync(path.dirname(outFile), { recursive: true });
if (arg('still', null)) { const buf = await grab(pages[0], plan[0].from); const f = outFile.replace(/\.mp4$/, `_still.${fmt === 'png' ? 'png' : 'jpg'}`); fs.writeFileSync(f, buf); log('still ->', f); chrome.kill(); process.exit(0); }

const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-vcodec', fmt === 'png' ? 'png' : 'mjpeg', '-i', '-',
  '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-movflags', '+faststart', outFile], { stdio: ['pipe', 'inherit', 'inherit'] });
const ffDone = new Promise((r) => ff.on('close', r));

const t0 = Date.now(), stats = [];
for (const sc of plan) {
  const ts = Date.now(), n = sc.to - sc.from, bufs = new Array(n); let next = 0, written = 0;
  await Promise.all(pages.map(async (p) => { for (;;) { const i = next++; if (i >= n) return; bufs[i] = await grab(p, sc.from + i);
    while (written < n && bufs[written]) { if (!ff.stdin.write(bufs[written])) await new Promise((r) => ff.stdin.once('drain', r)); bufs[written] = null; written++; } } }));
  while (written < n) { ff.stdin.write(bufs[written]); written++; }
  const sec = (Date.now() - ts) / 1000; stats.push({ scene: sc.id, frames: n, seconds: +sec.toFixed(1), ms_per_frame: Math.round(sec * 1000 / n) });
  log(`scene ${sc.id}: ${n} frames in ${sec.toFixed(1)} s (${Math.round(sec * 1000 / n)} ms/frame with ${workers} tabs)`);
}
ff.stdin.end(); await ffDone; chrome.kill();
const total = (Date.now() - t0) / 1000;
log(`total ${total.toFixed(1)} s for ${stats.reduce((a, s) => a + s.frames, 0)} frames -> ${outFile}`);
fs.writeFileSync(path.join(HERE, 'build/last_render.json'), JSON.stringify({ out: outFile, workers, format: fmt, total_seconds: +total.toFixed(1), scenes: stats, data: data.meta }, null, 2));
process.exit(0);
