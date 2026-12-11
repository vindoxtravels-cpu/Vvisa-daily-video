'use strict';
const D = window.DATA, FPS = 30;
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const outCubic = (x) => 1 - Math.pow(1 - clamp(x), 3);
const inOut = (x) => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const spring = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.exp(-7 * x) * Math.cos(10.5 * x));
const outBack = (x) => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
// shared reveal schedule for list-like scenes: item i of n appears at this scene-local time
const revealAt = (i, n, dur) => .7 + i * Math.max(.5, (dur * .75 - .7) / Math.max(1, n));
const fmtNum = (n, fmt) => (fmt ? fmt.replace('{:,}', Math.round(n).toLocaleString('en-US')) : String(Math.round(n)));
const NS = 'http://www.w3.org/2000/svg';
function h(tag, cls, css, parent, html) { const e = document.createElement(tag); if (cls) e.className = cls; if (css) Object.assign(e.style, css); if (html != null) e.innerHTML = html; if (parent) parent.appendChild(e); return e; }
const px = (z) => ({ left: z.x + 'px', top: z.y + 'px', width: z.w + 'px', height: z.h + 'px' });

// ---------- scene units (shadow + card) with spring-in / scale-out ----------
function unit(parent, z, { delay = 0, dir = [0, 70], shadow = true, cls = '' } = {}) {
  const u = h('div', '', { position: 'absolute', ...px(z) }, parent);
  if (shadow) h('div', 'shadow', { left: '18px', top: '18px', width: z.w + 'px', height: z.h + 'px' }, u);
  const c = h('div', 'card ' + cls, { inset: 0 }, u);
  return { u, c, z, delay, dir };
}
function animUnit(o, lt, dur, inDur, outDur) {
  const x = (lt - o.delay) / inDur, p = spring(x);
  const out = clamp((lt - (dur - outDur)) / outDur);
  const s = (.93 + .07 * p) * (1 - .05 * out);
  o.u.style.opacity = clamp(x * 3.2) * (1 - .5 * out);
  o.u.style.transform = `translate(${o.dir[0] * (1 - p)}px,${o.dir[1] * (1 - p)}px) scale(${s})`;
}

// ---------- shared header ----------
function buildHeader(root, sc) {
  h('div', 'tag', null, root, sc.tag);
  const counter = h('div', 'counter', null, root);
  const lab = h('span', null, null, counter, sc.counter.label), val = h('b', null, null, counter, '');
  if (sc.counter.clock) counter.style.display = 'none';
  const hl = h('div', 'headline', null, root);
  const words = sc.headline.split(/\s+/).map((w) => {
    const red = sc.red_italic_word && w.replace(/[?.,!]/g, '').toLowerCase() === sc.red_italic_word.toLowerCase();
    const e = h('span', 'w' + (red ? ' red' : ''), { opacity: 0 }, hl, w); e.dataset.red = red ? 1 : 0; return e;
  });
  return {
    update(t, lt) {
      const c = sc.counter;
      if (c.clock) { const m = Math.floor(t / 60), sec = Math.floor(t % 60); val.textContent = `${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`; }
      else if (c.to != null && c.steps) { const dur = sc.end - sc.start, step = Math.max(.5, (dur * .75 - .7) / c.to), v = lt < .7 ? 0 : clamp(Math.floor((lt - .7) / step) + 1, 0, c.to); val.textContent = v + ' / ' + c.to; }
      else if (c.to != null) { const k = inOut((lt - .45) / 1.3); val.textContent = fmtNum(lerp(c.from_ || 0, c.to, k), c.fmt); }
      else val.textContent = c.value;
      const cx = clamp((lt - .1) / .3); counter.style.opacity = cx; counter.style.transform = `translateY(${(1 - outCubic(cx)) * -14}px)`;
      words.forEach((e, i) => {
        const x = (t - sc.headlineTimes[i]) / .24, k = outBack(x), o = clamp(x * 4);
        e.style.opacity = o; e.style.transform = `translateY(${(1 - clamp(k)) * 26}px) scale(${.78 + .22 * k})`;
        if (e.dataset.red === '0') { const m = clamp(x * 1.4); const g = [182, 180, 176], n = [16, 12, 12]; e.style.color = `rgb(${g.map((v, j) => Math.round(lerp(v, n[j], m))).join(',')})`; }
      });
    },
  };
}

// ---------- SCENE 1 : hero card, isometric Australia + pin + calendar + price tag ----------
function scene1(root, sc) {
  const z = sc.graphic.zones[0], o = unit(root, z, { dir: [-60, 60] });
  const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', '0 0 1200 640');
  Object.assign(svg.style, { position: 'absolute', left: '-5px', top: '-5px', width: z.w + 'px', height: z.h + 'px' });
  svg.innerHTML = `
  <text x="60" y="78" font-family="JetBrains Mono,Menlo,monospace" font-size="26" fill="#86847E">// plan.2027</text>
  <g id="iso" transform="translate(600 420)">
    <polygon points="-330,0 0,170 0,204 -330,34" fill="#CFCBC3" stroke="#120E0A" stroke-width="5" stroke-linejoin="round"/>
    <polygon points="0,170 330,0 330,34 0,204" fill="#B9B5AC" stroke="#120E0A" stroke-width="5" stroke-linejoin="round"/>
    <polygon points="0,-170 330,0 0,170 -330,0" fill="#EFEDE8" stroke="#120E0A" stroke-width="5" stroke-linejoin="round"/>
    <g transform="scale(1 .5) rotate(45)"><path d="M-150 -40 L-120 -80 L-60 -90 L-30 -130 L10 -100 L40 -120 L70 -60 L110 -40 L150 20 L130 90 L90 110 L40 100 L0 130 L-60 110 L-100 70 L-150 50 Z M160 150 L190 140 L200 170 L170 180 Z" transform="translate(0 -10)" fill="#E8C48A" stroke="#120E0A" stroke-width="7" stroke-linejoin="round"/></g>
  </g>
  <ellipse id="pshadow" cx="600" cy="414" rx="34" ry="11" fill="#120E0A" opacity=".25"/>
  <g id="pin" transform="translate(600 400)">
    <polygon points="-48,-72 48,-72 0,0" fill="#FC381C" stroke="#120E0A" stroke-width="5" stroke-linejoin="round"/>
    <circle cx="0" cy="-104" r="64" fill="#FC381C" stroke="#120E0A" stroke-width="5"/>
    <polygon points="-40,-114 0,-132 40,-114 0,-96" fill="#1F6F6B" stroke="#120E0A" stroke-width="4" stroke-linejoin="round"/>
    <polygon points="-24,-104 -24,-86 0,-76 24,-86 24,-104 0,-94" fill="#175653" stroke="#120E0A" stroke-width="4" stroke-linejoin="round"/>
    <path d="M38 -114 V-88" stroke="#120E0A" stroke-width="4" stroke-linecap="round"/><circle cx="38" cy="-84" r="5" fill="#FC381C" stroke="#120E0A" stroke-width="3"/>
  </g>
  <g id="cal" transform="translate(880 96)">
    <rect x="0" y="0" width="236" height="250" rx="22" fill="#FCFCFC" stroke="#120E0A" stroke-width="5"/>
    <path d="M0 22 a22 22 0 0 1 22 -22 h192 a22 22 0 0 1 22 22 v38 h-236 Z" fill="#FC381C" stroke="#120E0A" stroke-width="5" stroke-linejoin="round"/>
    <text x="118" y="44" text-anchor="middle" font-family="JetBrains Mono,Menlo,monospace" font-weight="700" font-size="26" fill="#fff" letter-spacing="4">YEAR</text>
    <circle cx="52" cy="2" r="9" fill="#120E0A"/><circle cx="184" cy="2" r="9" fill="#120E0A"/>
    <g id="yr"><text id="yrt" x="118" y="168" text-anchor="middle" font-family="Space Grotesk,Avenir Next,Helvetica Neue,Arial,sans-serif" font-weight="700" font-size="76" fill="#100C0C">2026</text></g>
  </g>
  <g id="tag" transform="translate(190 230) rotate(-14)">
    <path d="M0 0 C-14 -30 -18 -52 -4 -74" fill="none" stroke="#120E0A" stroke-width="5" stroke-linecap="round"/>
    <polygon points="40,-34 200,-34 200,86 40,86 0,26" transform="translate(0 20)" fill="#FCFCFC" stroke="#120E0A" stroke-width="5" stroke-linejoin="round"/>
    <circle cx="36" cy="46" r="9" fill="#F4F2EE" stroke="#120E0A" stroke-width="4"/>
    <text x="124" y="102" text-anchor="middle" font-family="Space Grotesk,Avenir Next,Arial,sans-serif" font-weight="700" font-size="82" fill="#FC381C">$</text>
  </g>
  <g fill="none" stroke="#120E0A" stroke-width="5" stroke-linecap="round"><path d="M1060 470 h28 M1074 456 v28"/><path d="M130 500 h24 M142 488 v24"/></g>`;
  o.c.appendChild(svg);
  const g = (id) => svg.querySelector('#' + id);
  const pin = g('pin'), psh = g('pshadow'), cal = g('cal'), yr = g('yr'), yrt = g('yrt'), tag = g('tag'), iso = g('iso');
  return {
    units: [o],
    update(lt, dur) {
      animUnit(o, lt, dur, .55, .3);
      const pk = spring((lt - .25) / .6), bob = Math.abs(Math.sin(lt * 2.6)) * 14;
      pin.setAttribute('transform', `translate(600 ${400 - bob}) scale(${.4 + .6 * pk})`); pin.style.opacity = clamp((lt - .2) * 5);
      psh.setAttribute('rx', 34 - bob * .6); psh.setAttribute('opacity', .25 * clamp((lt - .2) * 5));
      const ck = spring((lt - .5) / .6);
      cal.setAttribute('transform', `translate(880 ${96 + (1 - ck) * -60})`); cal.style.opacity = clamp((lt - .45) * 5);
      const f = clamp((lt - 1.5) / .5), sy = f < .5 ? 1 - f * 2 : (f - .5) * 2;
      yrt.textContent = f < .5 ? '2026' : '2027'; yrt.setAttribute('fill', f >= .5 ? '#FC381C' : '#100C0C');
      yr.setAttribute('transform', `translate(0 130) scale(1 ${Math.max(.02, sy)}) translate(0 -130)`);
      const tk = spring((lt - .65) / .6);
      tag.setAttribute('transform', `translate(${190} ${230 + (1 - tk) * 70 + Math.sin(lt * 2.1) * 8}) rotate(${-14 + Math.sin(lt * 1.7) * 3})`); tag.style.opacity = clamp((lt - .6) * 5);
      iso.setAttribute('transform', `translate(600 ${420 - (1 - outCubic((lt) / .6)) * 24})`);
    },
  };
}

// ---------- SCENE 2 : UI form card + isometric price tag counting to 2,500 ----------
function scene2(root, sc) {
  const [zl, zr] = sc.graphic.zones;
  const L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [0, 90] });
  h('div', 'dots3', null, L.c, '<i></i><i></i><i></i>');
  h('div', 'mono', { position: 'absolute', left: '40px', top: '82px', font: '500 22px var(--mono)', color: 'var(--grey)' }, L.c, 'new application');
  h('div', null, { position: 'absolute', left: '40px', top: '124px', font: '700 62px/1 var(--sans)', letterSpacing: '-.02em' }, L.c, 'Student visa');
  h('div', null, { position: 'absolute', left: '40px', top: '202px', font: '500 28px var(--mono)', color: 'var(--grey)' }, L.c, 'subclass 500');
  const rows = [0, 1, 2].map((i) => {
    const r = h('div', null, { position: 'absolute', left: '40px', top: 280 + i * 70 + 'px', width: '500px', height: '46px', borderRadius: '14px', background: '#EDEBE6', border: '3px solid #120E0A' }, L.c);
    h('div', null, { position: 'absolute', left: '16px', top: '14px', width: [220, 300, 170][i] + 'px', height: '12px', borderRadius: '6px', background: '#B6B4B0' }, r);
    h('div', null, { position: 'absolute', right: '12px', top: '8px', width: '26px', height: '26px', borderRadius: '50%', background: 'var(--green)', border: '3px solid #120E0A', color: '#120E0A', font: '700 18px/20px var(--sans)', textAlign: 'center' }, r, '✓');
    return r;
  });
  const chip = h('div', 'chip', { left: '40px', top: '494px', transformOrigin: '0 50%' }, L.c, 'from AUD 2,500');
  // right card: isometric price tag
  const svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', '0 0 580 600');
  Object.assign(svg.style, { position: 'absolute', left: '-5px', top: '-5px', width: zr.w + 'px', height: zr.h + 'px' });
  svg.innerHTML = `
  <text x="40" y="64" font-family="JetBrains Mono,Menlo,monospace" font-size="24" fill="#86847E">// fee</text>
  <g id="coins" transform="translate(430 500)"><g stroke="#120E0A" stroke-width="5" stroke-linejoin="round">
   <path d="M-60 24 v20 a60 24 0 0 0 120 0 v-20 z" fill="#E8C48A"/><ellipse cx="0" cy="24" rx="60" ry="24" fill="#F6DDAA"/>
   <path d="M-60 -10 v20 a60 24 0 0 0 120 0 v-20 z" fill="#E8C48A"/><ellipse cx="0" cy="-10" rx="60" ry="24" fill="#F6DDAA"/></g></g>
  <g id="tagr" transform="translate(290 300) rotate(-9)">
    <path d="M-40 -170 C-80 -240 -50 -280 0 -290" fill="none" stroke="#120E0A" stroke-width="6" stroke-linecap="round"/>
    <polygon points="-120,-180 190,-180 190,140 -120,140 -190,-20" transform="translate(0 0)" fill="#FCFCFC" stroke="#120E0A" stroke-width="6" stroke-linejoin="round"/>
    <circle cx="-120" cy="-130" r="14" fill="#F4F2EE" stroke="#120E0A" stroke-width="5"/>
    <text x="35" y="-96" text-anchor="middle" font-family="JetBrains Mono,Menlo,monospace" font-weight="600" font-size="30" fill="#86847E" letter-spacing="6">FROM AUD</text>
    <text id="amt" x="35" y="20" text-anchor="middle" font-family="Space Grotesk,Avenir Next,Helvetica Neue,Arial,sans-serif" font-weight="700" font-size="112" fill="#FC381C" letter-spacing="-3">0</text>
    <rect x="-70" y="60" width="210" height="14" rx="7" fill="#EDEBE6" stroke="#120E0A" stroke-width="3"/>
    <rect x="-70" y="90" width="150" height="14" rx="7" fill="#EDEBE6" stroke="#120E0A" stroke-width="3"/>
  </g>`;
  R.c.appendChild(svg);
  const amt = svg.querySelector('#amt'), tagr = svg.querySelector('#tagr'), coins = svg.querySelector('#coins');
  return {
    units: [L, R],
    update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      rows.forEach((r, i) => { const k = spring((lt - .5 - i * .18) / .45); r.style.opacity = clamp((lt - .5 - i * .18) * 6); r.style.transform = `translateX(${(1 - k) * -40}px)`; });
      const cnt = inOut((lt - .5) / 1.3); amt.textContent = Math.round(2500 * cnt).toLocaleString('en-US');
      const land = spring((lt - 1.75) / .5); const bump = lt > 1.75 ? 1 + .06 * (1 - land) : 1;
      tagr.setAttribute('transform', `translate(290 ${300 + Math.sin(lt * 2) * 6}) rotate(${-9 + Math.sin(lt * 1.5) * 2}) scale(${bump})`);
      coins.setAttribute('transform', `translate(430 ${500 + (1 - spring((lt - 1.0) / .5)) * 90})`);
      const pulse = lt > 1.85 ? 1 + .07 * Math.sin(clamp((lt - 1.85) / .6) * Math.PI) : 1;
      chip.style.transform = `scale(${pulse * spring((lt - 1.3) / .4)})`;
    },
  };
}

// ---------- placeholder for scenes 3-12 (graphics not built yet) ----------
function placeholder(root, sc) {
  const us = sc.graphic.zones.map((z, i) => { const o = unit(root, z, { delay: i * .12, dir: [0, 70] }); h('div', 'ph', null, o.c, `${z.id}<br>(${sc.layout})`); return o; });
  return { units: us, update(lt, dur) { us.forEach((o) => animUnit(o, lt, dur, .5, .3)); } };
}

// ---------- build all scenes ----------
const stageScenes = document.getElementById('scenes');
const pbar = D.meta.progress_bar ? h('div', null, { position: 'absolute', left: 0, bottom: 0, height: '8px', width: '0px', background: '#FC381C', zIndex: 20 }, document.getElementById('stage')) : null;
const BUILD = { 1: scene1, 2: scene2, ...(window.SCENES_3_12 || {}) };
const TPL = { hero: scene1, ...(window.TEMPLATES_KN || {}) };
const scenes = D.scenes.map((sc) => {
  const root = h('div', 'scene', null, stageScenes);
  const header = buildHeader(root, sc);
  const gfx = (sc.template ? (TPL[sc.template] || placeholder) : (BUILD[sc.id] || placeholder))(root, sc);
  return { sc, root, header, gfx };
});

// ---------- avatar ----------
const POSES = ['idle', 'open_hands', 'thumbs_up', 'shrug', 'point_up', 'point_right'];
const MOUTHS = ['rest', 'mbp', 'ee', 'ah', 'oh', 'fv', 'th', 'grin'];
const av = document.getElementById('avatar');
const poseImg = {}, mouthImg = {};
POSES.forEach((p) => { const i = new Image(); i.src = `../../avatar/final/poses/${p}.png`; av.appendChild(i); poseImg[p] = i; });
MOUTHS.forEach((m) => { const i = new Image(); i.src = `../../avatar/final/mouths/${m}.png`; av.appendChild(i); mouthImg[m] = i; });
const blink = document.createElementNS(NS, 'svg'); blink.setAttribute('viewBox', '0 0 640 520'); av.appendChild(blink);
const EYES = [[289.0, 184.2], [351.0, 184.2]];
blink.innerHTML = EYES.map(([x, y]) => `<rect class="lid" x="${x - 14.5}" y="${y - 16}" width="29" height="32" rx="6" fill="#E0AA84"/><path class="lash" d="M${x - 11} ${y + 3} Q${x} ${y + 9} ${x + 11} ${y + 3}" fill="none" stroke="#2A2024" stroke-width="3.6" stroke-linecap="round"/>`).join('');
const lids = [...blink.querySelectorAll('.lid')], lashes = [...blink.querySelectorAll('.lash')];
const blinkTimes = []; { let t = 1.3, k = 0; while (t < 400) { blinkTimes.push(t); t += 3 + (Math.sin(++k * 12.9898) * 43758.5453 % 1 + 1) % 1; } }   // every 3-4 s
function blinkAmount(t) {
  for (const b of blinkTimes) { const x = (t - b) / .17; if (x >= 0 && x <= 1) return Math.sin(x * Math.PI); if (b > t) break; }
  return 0;
}
function updateAvatar(t, frame, si) {
  const sc = D.scenes[si];
  POSES.forEach((p) => { poseImg[p].style.display = p === sc.pose ? 'block' : 'none'; });
  MOUTHS.forEach((m) => { mouthImg[m].style.display = m === D.mouth[Math.min(frame, D.mouth.length - 1)] ? 'block' : 'none'; });
  blink.style.display = 'block';
  const c = blinkAmount(t);
  lids.forEach((l) => { l.setAttribute('height', 32 * clamp(c * 1.25)); });
  lashes.forEach((l) => { l.style.opacity = c > .8 ? 1 : 0; });
  const lt = t - sc.start, settle = 1 + .035 * (1 - spring(lt / .45));
  const breathe = 1 + .011 * Math.sin(t * 2 * Math.PI / 2.6), sway = .45 * Math.sin(t * 2 * Math.PI / 3.1);
  av.style.transform = `rotate(${sway}deg) scale(${settle * (1 + .004 * Math.sin(t * 2 * Math.PI / 2.6))}, ${settle * breathe})`;
}

// ---------- halftone-dot wipe, left to right ----------
const cv = document.getElementById('wipe'), cx = cv.getContext('2d');
const PITCH = 40, R = PITCH * .74, HALF = (D.meta.wipe_half || .26), BOUNDS = D.scenes.slice(0, -1).map((s) => s.end);
function drawWipe(t) {
  cx.clearRect(0, 0, 1920, 1080);
  const bi = BOUNDS.findIndex((e) => Math.abs(t - e) < HALF); if (bi < 0) return; const b = BOUNDS[bi], vr = D.meta.wipe_variants ? bi % 4 : 0;
  const p = (t - (b - HALF)) / (2 * HALF), cover = p < .5, q = cover ? p / .5 : (p - .5) / .5;
  cx.fillStyle = '#181818'; cx.beginPath();
  for (let gy = 0; gy * PITCH < 1080 + PITCH; gy++) for (let gx = 0; gx * PITCH < 1920 + PITCH; gx++) {
    const x = gx * PITCH + PITCH / 2 - (gy % 2) * PITCH / 2, y = gy * PITCH + PITCH / 2, xn = clamp(x / 1920), yn = clamp(y / 1080);
    const ph = vr === 0 ? xn * .52 + yn * .06 : vr === 1 ? (1 - xn) * .52 + yn * .06 : vr === 2 ? yn * .52 + xn * .06 : Math.min(.58, Math.hypot(xn - .5, (yn - .5) * .56) * .8);
    const local = outCubic(clamp((q - ph) / .42));      // sweep left -> right in both phases
    const r = R * (cover ? local : 1 - local); if (r < .4) continue;
    cx.moveTo(x + r, y); cx.arc(x, y, r, 0, Math.PI * 2);
  }
  cx.fill();
}

// ---------- main entry ----------
let current = -1;
window.__render = function (t) {
  let si = D.scenes.findIndex((s) => t >= s.start && t < s.end); if (si < 0) si = t < 0 ? 0 : D.scenes.length - 1;
  if (si !== current) { scenes.forEach((s, i) => { s.root.style.display = i === si ? 'block' : 'none'; }); current = si; }
  const S = scenes[si], lt = t - S.sc.start, dur = S.sc.end - S.sc.start;
  S.header.update(t, lt); S.gfx.update(lt, dur); if (pbar) pbar.style.width = 1920 * clamp(t / D.meta.total_seconds) + 'px';
  updateAvatar(t, Math.round(t * FPS), si); drawWipe(t);
  return si;
};
window.__ready = Promise.all([document.fonts.ready, ...Object.values(poseImg), ...Object.values(mouthImg)].map((x) => (x instanceof HTMLImageElement ? (x.decode ? x.decode().catch(() => {}) : Promise.resolve()) : x))).then(() => true);
