'use strict';
// Kannada video templates. Each template(root, sc) -> {units, update(lt, dur)}; params live in sc.p, zones in sc.graphic.zones.
// Uses helpers from app.js (h, unit, animUnit, spring, clamp, lerp, inOut, outCubic, revealAt, NS) resolved at call time.
(function () {
  const T = (p, html, css, cls) => h('div', cls || '', { position: 'absolute', ...css }, p, html);
  const svgIn = (parent, z, vb, inner) => { const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', vb); Object.assign(s.style, { position: 'absolute', left: '-5px', top: '-5px', width: z.w + 'px', height: z.h + 'px' }); s.innerHTML = inner; parent.appendChild(s); return s; };
  const pop = (el, lt, t0, dy = 30, dx = 0) => { const k = spring((lt - t0) / .45); el.style.opacity = clamp((lt - t0) * 6); el.style.transform = `translate(${(1 - k) * dx}px,${(1 - k) * dy}px)`; };
  const STK = 'stroke="#120E0A" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"';
  const MONO = 'font-family="JetBrains Mono,Menlo,monospace"', SANS = 'font-family="Space Grotesk,Avenir Next,Arial,sans-serif"';
  const lbl = (p, t, css) => T(p, t, { font: '500 24px var(--mono)', color: 'var(--grey)', letterSpacing: '.04em', ...css });
  const ICON = {
    cap: `<polygon points="50,20 95,40 50,60 5,40" fill="#1F6F6B" ${STK}/><path d="M26 52 v20 c14 12 34 12 48 0 v-20" fill="#175653" ${STK}/><path d="M92 42 v28" ${STK}/>`,
    globe: `<circle cx="50" cy="50" r="38" fill="#4C92C4" ${STK}/><ellipse cx="50" cy="50" rx="16" ry="38" fill="none" ${STK}/><path d="M12 50 H88 M18 28 H82 M18 72 H82" fill="none" ${STK}/>`,
    bag: `<rect x="10" y="30" width="80" height="54" rx="10" fill="#E8C48A" ${STK}/><path d="M36 30 v-10 h28 v10 M10 56 H90" fill="none" ${STK}/>`,
    plane: `<path d="M8 56 L92 30 L66 90 L52 62 Z" fill="#FCFCFC" ${STK}/><path d="M52 62 L92 30" fill="none" ${STK}/>`,
    star: `<polygon points="50,8 61,38 93,40 68,60 77,92 50,74 23,92 32,60 7,40 39,38" fill="#E8C48A" ${STK}/>`,
    building: `<polygon points="50,10 92,34 8,34" fill="#FC381C" ${STK}/><rect x="14" y="34" width="72" height="50" fill="#EFEDE8" ${STK}/><path d="M32 42 v34 M50 42 v34 M68 42 v34" fill="none" ${STK}/><rect x="8" y="84" width="84" height="10" rx="3" fill="#B9B5AC" ${STK}/>`,
    lock: `<path d="M30 44 v-12 a20 20 0 0 1 40 0 v12" fill="none" ${STK} stroke-width="8"/><rect x="18" y="44" width="64" height="46" rx="10" fill="#E8C48A" ${STK}/><circle cx="50" cy="66" r="6" fill="#120E0A"/>`,
    flag: `<path d="M24 92 V10" fill="none" ${STK} stroke-width="7"/><path d="M24 14 H84 L70 32 L84 50 H24 Z" fill="#FC381C" ${STK}/>`,
    check: `<circle cx="50" cy="50" r="40" fill="#36D881" ${STK}/><path d="M30 52 L45 67 L72 34" fill="none" ${STK} stroke-width="9"/>`,
    cross: `<circle cx="50" cy="50" r="40" fill="#FC381C" ${STK}/><path d="M33 33 L67 67 M67 33 L33 67" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/>`,
    cal: `<rect x="12" y="18" width="76" height="72" rx="10" fill="#FCFCFC" ${STK}/><path d="M12 40 H88" ${STK}/><path d="M32 10 v16 M68 10 v16" ${STK}/>`,
    clip: `<rect x="18" y="14" width="64" height="78" rx="8" fill="#FCFCFC" ${STK}/><rect x="36" y="6" width="28" height="16" rx="5" fill="#E8C48A" ${STK}/><path d="M32 44 H68 M32 60 H68 M32 76 H56" fill="none" ${STK}/>`,
    coin: `<circle cx="50" cy="50" r="40" fill="#E8C48A" ${STK}/><circle cx="50" cy="50" r="26" fill="none" ${STK}/><path d="M50 34 v32 M42 42 h12 a6 6 0 0 1 0 12 h-12" fill="none" ${STK} stroke-width="5"/>`,
    laptop: `<rect x="18" y="22" width="64" height="44" rx="6" fill="#FCFCFC" ${STK}/><path d="M6 76 H94 l-8 -10 H14 Z" fill="#B9B5AC" ${STK}/><path d="M32 38 l8 8 l-8 8 M48 54 h14" fill="none" ${STK}/>`,
    gear: `<circle cx="50" cy="50" r="22" fill="#B9B5AC" ${STK}/><circle cx="50" cy="50" r="8" fill="#FCFCFC" ${STK}/><path d="M50 8 v14 M50 78 v14 M8 50 h14 M78 50 h14 M20 20 l10 10 M70 70 l10 10 M80 20 l-10 10 M30 70 l-10 10" fill="none" ${STK} stroke-width="9"/>`,
    heart: `<path d="M50 88 C10 58 6 30 26 20 C40 14 50 26 50 32 C50 26 60 14 74 20 C94 30 90 58 50 88 Z" fill="#FC381C" ${STK}/><path d="M50 36 v26 M37 49 h26" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>`,
    bell: `<path d="M50 12 c-18 0 -26 14 -26 30 v16 l-10 14 h72 l-10 -14 v-16 c0 -16 -8 -30 -26 -30 Z" fill="#F5B942" ${STK}/><path d="M40 82 a10 10 0 0 0 20 0" fill="#E8A33D" ${STK}/>`,
    play: `<rect x="8" y="22" width="84" height="56" rx="16" fill="#FC381C" ${STK}/><polygon points="42,36 42,64 68,50" fill="#fff" ${STK} stroke-width="3"/>`,
    doc: `<path d="M24 8 H62 L80 26 V92 H24 Z" fill="#FCFCFC" ${STK}/><path d="M62 8 V26 H80" fill="none" ${STK}/><path d="M36 48 H68 M36 62 H68 M36 76 H56" fill="none" ${STK}/>`,
    book: `<path d="M50 24 C38 14 22 14 10 18 V78 C22 74 38 74 50 84 C62 74 78 74 90 78 V18 C78 14 62 14 50 24 Z M50 24 V84" fill="#E8C48A" ${STK}/>`,
    person: `<circle cx="50" cy="32" r="18" fill="#E0AA84" ${STK}/><path d="M16 90 c0 -26 16 -38 34 -38 s34 12 34 38 Z" fill="#1F6F6B" ${STK}/>`,
    clock: `<circle cx="50" cy="50" r="40" fill="#FCFCFC" ${STK}/><path d="M50 24 V50 L68 62" fill="none" ${STK} stroke-width="7"/>`,
    up: `<path d="M50 12 L88 56 H62 V88 H38 V56 H12 Z" fill="#36D881" ${STK}/>`,
    down: `<path d="M50 88 L12 44 H38 V12 H62 V44 H88 Z" fill="#FC381C" ${STK}/>`,
    mag: `<circle cx="42" cy="42" r="28" fill="rgba(76,146,196,.25)" ${STK} stroke-width="7"/><path d="M64 64 L90 90" ${STK} stroke-width="10"/>`,
  };
  const icon = (parent, name, size, css) => { const e = T(parent, `<svg viewBox="0 0 100 100" width="${size}" height="${size}">${ICON[name]}</svg>`, { width: size + 'px', height: size + 'px', ...css }); return e; };
  const mark = (parent, kind, css) => {      // 56 px status badge
    const m = T(parent, '', { width: '54px', height: '54px', borderRadius: '14px', border: '4px solid #120E0A', font: '700 34px/46px var(--sans)', textAlign: 'center', ...css });
    const S = { x: ['#FC381C', '#fff', '✕'], ok: ['#36D881', '#120E0A', '✓'], q: ['#FCFCFC', '#86847E', '?'], w: ['#F5B942', '#120E0A', '!'] }[kind]; m.style.background = S[0]; m.style.color = S[1]; m.textContent = S[2]; return m;
  };
  const fit = (t, w, max, k = .5) => Math.min(max, Math.floor(w / (t.length * k)));

  // ---- checklist : rows with status marks (x = missing/struck, ok = ticked, q = open question, w = warning) + optional stamp ----
  function checklist(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [-80, 0] }), P = sc.p, items = P.items.map((x) => (typeof x === 'string' ? [x, P.mark || 'w'] : x)), n = items.length;
    lbl(o.c, '// ' + P.title, { left: '44px', top: '34px' });
    const rh = n <= 2 ? 150 : n === 3 ? 124 : 104, gap = 18, y0 = 96;
    const rows = items.map(([t, k], i) => {
      const r = T(o.c, '', { left: '44px', top: y0 + i * (rh + gap) + 'px', width: (z.w - 88 - 10) + 'px', height: rh + 'px', background: '#FCFCFC' }, 'row');
      const m = mark(r, k, { left: '24px', top: (rh - 54) / 2 - 3 + 'px' });
      const tx = T(r, t, { left: '110px', top: (rh - 52) / 2 - 3 + 'px', font: '700 44px/52px var(--sans)', letterSpacing: '-.01em', whiteSpace: 'nowrap' });
      const strike = T(r, '', { left: '108px', top: rh / 2 - 5 + 'px', height: '6px', background: '#FC381C', borderRadius: '3px', width: '0px' });
      return { r, m, tx, strike, k, w: t.length * 23 + 10 };
    });
    const st = P.stamp ? T(o.c, P.stamp, { right: '50px', bottom: '50px', font: '700 46px var(--mono)', color: 'var(--red)', border: '5px solid var(--red)', padding: '10px 22px', borderRadius: '14px', transformOrigin: '100% 100%', background: 'rgba(252,252,252,.9)' }) : null;
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3);
      rows.forEach((x, i) => {
        const t0 = revealAt(i, n, dur); pop(x.r, lt, t0, 0, -50);
        const mk = spring((lt - t0 - .3) / .35); x.m.style.transform = `scale(${x.k === 'q' ? 1 + .07 * Math.sin(lt * 5 + i) : .4 + .6 * mk})`; x.m.style.opacity = clamp((lt - t0 - .25) * 8);
        x.strike.style.width = (x.k === 'x' ? x.w * outCubic((lt - t0 - .5) / .4) : 0) + 'px';
        if (x.k === 'x') x.tx.style.color = lt > t0 + .6 ? '#86847E' : '#100C0C';
        if (x.k === 'ok') x.r.style.background = `rgb(${252 - 40 * clamp((lt - t0 - .35) * 4)},${252 - 4 * clamp((lt - t0 - .35) * 4)},${252 - 30 * clamp((lt - t0 - .35) * 4)})`;
      });
      if (st) { const t0 = revealAt(n, n, dur) - .1, k = spring((lt - t0) / .35); st.style.opacity = clamp((lt - t0) * 8); st.style.transform = `rotate(${-7 + Math.sin(lt * 5) * 1.2}deg) scale(${1.7 - .7 * k})`; }
    } };
  }

  // ---- flow : nodes joined by arrows, a progress dot travels the path; kind ok/warn/bad/lock ----
  function flow(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 80] }), P = sc.p, n = P.nodes.length, pad = 44, gap = 80, nw = (z.w - 2 * pad - (n - 1) * gap) / n, ny = 120, nh = 300;
    lbl(o.c, '// path', { left: '44px', top: '34px' });
    const COL = { ok: '#1F6F6B', warn: '#E8A33D', bad: '#FC381C', lock: '#86847E' };
    const nodes = P.nodes.map(([t, sub, kind], i) => {
      const x = pad + i * (nw + gap), c = T(o.c, '', { left: x + 'px', top: ny + 'px', width: nw + 'px', height: nh + 'px', background: '#FCFCFC' }, 'row');
      c.style.borderRadius = '26px'; c.style.borderWidth = '4px';
      const band = T(c, '', { left: '0', top: '0', right: '0', height: '16px', background: COL[kind], borderRadius: '22px 22px 0 0' });
      T(c, String(i + 1).padStart(2, '0'), { left: '24px', top: '36px', font: '500 24px var(--mono)', color: 'var(--grey)' });
      const big = T(c, t, { left: '24px', top: '84px', width: nw - 48 + 'px', font: `700 ${nw > 330 ? 40 : 36}px/1.08 var(--sans)`, letterSpacing: '-.01em' });
      T(c, sub, { left: '24px', bottom: '30px', width: nw - 48 + 'px', font: '500 24px/1.25 var(--mono)', color: 'var(--grey)' });
      const lk = kind === 'lock' ? icon(c, 'lock', 64, { right: '22px', top: '30px' }) : null;
      return { c, kind, x, big, lk };
    });
    const arrows = P.nodes.slice(1).map((_, i) => { const ax = pad + (i + 1) * nw + i * gap + 8;
      return svgIn(o.c, { w: z.w, h: z.h }, `0 0 ${z.w} ${z.h}`, `<g transform="translate(${ax} ${ny + nh / 2})"><path class="ln" d="M0 0 H${gap - 28}" fill="none" ${STK} stroke-width="7" stroke-dasharray="${gap}" stroke-dashoffset="${gap}"/><path class="hd" d="M${gap - 40} -18 L${gap - 14} 0 L${gap - 40} 18" fill="none" ${STK} stroke-width="7" opacity="0"/></g>`); });
    const rail = svgIn(o.c, { w: z.w, h: z.h }, `0 0 ${z.w} ${z.h}`, `<path d="M${pad + nw / 2} 520 H${pad + (n - 1) * (nw + gap) + nw / 2}" stroke="#B6B4B0" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 14"/>${P.nodes.map((_, i) => `<circle cx="${pad + i * (nw + gap) + nw / 2}" cy="520" r="14" fill="#FCFCFC" ${STK} stroke-width="4"/>`).join('')}<circle id="dot" cx="${pad + nw / 2}" cy="520" r="14" fill="#FC381C" ${STK} stroke-width="4"/>`);
    const dot = rail.querySelector('#dot');
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3);
      let cur = 0;
      nodes.forEach((nd, i) => { const t0 = revealAt(i, n, dur) + .1; pop(nd.c, lt, t0, 40); if (lt > t0) cur = i;
        if (nd.kind === 'bad' && lt > t0 + .3) nd.c.style.transform += ` translateX(${Math.sin(lt * 40) * 3 * clamp(1 - (lt - t0 - .3) * 1.5)}px)`;
        if (nd.kind === 'bad') nd.c.style.background = `rgb(252,${252 - 70 * clamp((lt - t0 - .3) * 3)},${252 - 80 * clamp((lt - t0 - .3) * 3)})`;
        if (nd.lk) { const open = P.gated && lt > revealAt(n - 1, n, dur) + .9; nd.lk.style.opacity = open ? Math.max(0, 1 - (lt - revealAt(n - 1, n, dur) - .9) * 5) : 1; nd.c.firstChild.style.background = open ? '#36D881' : COL.lock; } });
      arrows.forEach((a, i) => { const k = clamp((lt - revealAt(i + 1, n, dur) + .15) / .35); a.querySelector('.ln').setAttribute('stroke-dashoffset', 80 * (1 - k)); a.querySelector('.hd').setAttribute('opacity', k > .85 ? 1 : 0); });
      dot.setAttribute('cx', pad + nw / 2 + (nw + gap) * (cur + clamp((lt - revealAt(Math.min(cur + 1, n - 1), n, dur) + .35) / .4) * (cur < n - 1 ? 1 : 0)));
    } };
  }

  // ---- steps : triptych staircase cards ----
  function steps(root, sc) {
    const us = sc.graphic.zones.map((z, i) => unit(root, z, { delay: i * .14, dir: [0, 80] })), P = sc.p, icons = P.icons || ['building', 'globe', 'bag'];
    us.forEach((u, i) => { lbl(u.c, '// 0' + (i + 1), { left: '34px', top: '30px' }); icon(u.c, icons[i], 170, { left: (u.z.w - 170) / 2 + 'px', top: '110px' });
      T(u.c, P.items[i][0].toUpperCase(), { left: '0', right: '0', top: '340px', textAlign: 'center', font: '700 50px var(--sans)', letterSpacing: '-.02em' });
      lbl(u.c, P.items[i][1], { left: '0', right: '0', top: '412px', textAlign: 'center', font: '500 24px var(--mono)' }); });
    return { units: us, update(lt, dur) { us.forEach((u, i) => { animUnit(u, lt, dur, .5, .3); u.u.style.transform += ` translateY(${-i * 60 * spring((lt - .9 - i * .5) / .6)}px)`; u.c.style.background = lt > revealAt(i, 3, dur) + .3 ? '#FCFCFC' : '#F1EFEA'; }); } };
  }

  // ---- compare : two cards with a big symbol between them (+ optional pills inside the right card) ----
  function compare(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [90, 0] }), P = sc.p;
    [[L, P.left, 'left'], [R, P.right, 'right']].forEach(([u, d]) => { icon(u.c, d[2], 150, { left: (u.z.w - 150) / 2 + 'px', top: '50px' });
      T(u.c, d[0], { left: '0', right: '0', top: '230px', textAlign: 'center', font: '400 90px/1 var(--cond)', letterSpacing: '.01em' }); lbl(u.c, d[1], { left: '0', right: '0', top: '330px', textAlign: 'center' }); });
    const chips = (P.chips || []).map((t, i) => T(R.c, t, { left: '90px', top: 390 + i * 66 + 'px', width: '400px', textAlign: 'center', font: '700 28px/1 var(--sans)', background: '#EDEBE6', border: '3px solid #120E0A', borderRadius: '999px', padding: '13px 0' }));
    const sym = T(root, P.symbol, { left: zl.x + zl.w + 22 - 70 + 'px', top: zl.y + zl.h / 2 - 70 + 'px', width: '140px', height: '140px', borderRadius: '50%', background: '#FC381C', border: '5px solid #120E0A', color: '#fff', font: '700 100px/124px var(--sans)', textAlign: 'center', zIndex: 5 });
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      const k = spring((lt - 1.2) / .4); sym.style.opacity = clamp((lt - 1.2) * 8) * (1 - clamp((lt - dur + .3) / .3)); sym.style.transform = `scale(${.3 + .7 * k}) rotate(${(1 - k) * -40}deg)`;
      chips.forEach((c, i) => pop(c, lt, 2.6 + i * .55, 20));
      R.c.style.background = lt > 1.5 ? '#EEF0EA' : '#FCFCFC';
    } };
  }

  // ---- question : big wobbling "?" + stacked chips ----
  function question(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [0, 90] }), P = sc.p;
    lbl(L.c, '// question', { left: '40px', top: '34px' });
    const q = T(L.c, P.big, { left: '0', right: '0', top: '40px', textAlign: 'center', font: '400 470px/1 var(--cond)', color: 'var(--red)', textShadow: '10px 10px 0 #120E0A' });
    lbl(R.c, '// thinking…', { left: '40px', top: '34px' });
    const ch = P.chips.map((t, i) => T(R.c, t, { left: '40px', top: 120 + i * 170 + 'px', font: `700 ${Math.min(54, Math.floor(440 / (t.length * .56)))}px/1 var(--sans)`, background: i ? '#FC381C' : '#EDEBE6', color: i ? '#fff' : '#100C0C', border: '4px solid #120E0A', borderRadius: '999px', padding: '26px 36px', whiteSpace: 'nowrap', transformOrigin: '0 50%' }));
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      q.style.transform = `rotate(${Math.sin(lt * 2.2) * 5}deg) scale(${spring((lt - .3) / .6) * (1 + .03 * Math.sin(lt * 4))})`;
      ch.forEach((c, i) => { const k = spring((lt - .7 - i * .8) / .4); c.style.opacity = clamp((lt - .7 - i * .8) * 6); c.style.transform = `scale(${k})`; });
    } };
  }

  // ---- progress : 5-step track, only step 1 done ----
  function progress(root, sc) {
    const [zt, zb, zc] = sc.graphic.zones, Tp = unit(root, zt, { dir: [-80, 0] }), Bt = unit(root, zb, { delay: .12, dir: [-80, 0] }), Ch = unit(root, zc, { delay: .24, dir: [80, 0] }), P = sc.p, n = P.labels.length;
    lbl(Tp.c, '// journey', { left: '40px', top: '30px' });
    const gx = (i) => 100 + i * (800 / (n - 1)), svg = svgIn(Tp.c, Tp.z, '0 0 1000 300', `<path d="M${gx(0)} 150 H${gx(n - 1)}" stroke="#B6B4B0" stroke-width="10" stroke-linecap="round"/><path id="done" d="M${gx(0)} 150 H${gx(0)}" stroke="#36D881" stroke-width="10" stroke-linecap="round"/>${P.labels.map((l, i) => `<circle cx="${gx(i)}" cy="150" r="30" fill="${i < P.active ? '#36D881' : '#FCFCFC'}" ${STK}/>${i < P.active ? `<path d="M${gx(i) - 12} 150 l9 10 l17 -20" fill="none" ${STK} stroke-width="7"/>` : ''}<text x="${gx(i)}" y="226" text-anchor="middle" ${MONO} font-size="22" font-weight="600" fill="#86847E">${l}</text>`).join('')}`);
    const done = svg.querySelector('#done');
    T(Bt.c, (P.msg ? P.msg[0] : 'Admission is') + ' <span style="color:var(--red);font-family:var(--serif);font-style:italic;font-weight:400;font-size:1.14em">' + (P.msg ? P.msg[1] : 'just step one') + '</span>', { left: '44px', top: '60px', width: '900px', font: '700 56px/1.15 var(--sans)', letterSpacing: '-.01em' });
    const bar = T(Bt.c, '<i></i>', { left: '44px', top: '236px', width: '900px', height: '40px' }, 'bar'), fill = bar.firstChild;
    T(Ch.c, `${P.active} / ${n}`, { left: '0', right: '0', top: '14px', textAlign: 'center', font: '400 130px/1 var(--cond)', color: 'var(--red)' }); lbl(Ch.c, 'steps done', { left: '0', right: '0', top: '150px', textAlign: 'center' });
    return { units: [Tp, Bt, Ch], update(lt, dur) { [Tp, Bt, Ch].forEach((u) => animUnit(u, lt, dur, .5, .3)); const k = inOut((lt - .8) / 1.3); done.setAttribute('d', `M${gx(0)} 150 H${gx(0) + (gx(P.active - 1) - gx(0)) * k}`); fill.style.width = 100 * P.active / n * k + '%'; } };
  }

  // ---- bigword : huge condensed word that is swapped for a red one ----
  function bigword(root, sc) {
    const zs = sc.graphic.zones, o = unit(root, zs[0], { dir: [-80, 0] }), P = sc.p, z = zs[0], A = P.words[0], B = P.words[1];
    const sa = fit(A, z.w - 100, 190, .46), sb = fit(B, z.w - 100, 230, .46), top = (z.h - 260) / 2 - 20;
    const a = T(o.c, A, { left: '50px', top: top + 'px', font: `400 ${sa}px/1.1 var(--cond)`, whiteSpace: 'nowrap' });
    const strike = T(o.c, '', { left: '50px', top: top + sa * .55 + 'px', height: '12px', background: '#FC381C', borderRadius: '6px', width: '0px' });
    const b = T(o.c, B, { left: '0', top: '0', width: z.w - 10 + 'px', height: z.h - 10 + 'px', boxSizing: 'border-box', paddingLeft: '50px', paddingTop: top - 10 + 'px', borderRadius: '38px', font: `400 ${sb}px/1.1 var(--cond)`, whiteSpace: 'nowrap', color: 'var(--red)', background: '#FCFCFC', clipPath: 'inset(0 100% 0 0)' });
    lbl(o.c, P.sub, { left: '50px', bottom: '38px', font: '500 28px var(--mono)' });
    const extra = zs.slice(1).map((zz, i) => { const u = unit(root, zz, { delay: .12 + i * .12, dir: [i ? 80 : -80, 0] }); if (i === 0) { icon(u.c, 'flag', 140, { left: '40px', top: '60px' }); T(u.c, 'going to Australia<br>isn\'t the problem', { left: '200px', top: '70px', font: '700 44px/1.15 var(--sans)' }); } else { icon(u.c, 'check', 170, { left: (zz.w - 170) / 2 + 'px', top: '30px' }); } return u; });
    return { units: [o, ...extra], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3); extra.forEach((u) => animUnit(u, lt, dur, .5, .3));
      const ts = P.fast ? 1.0 : Math.min(dur * .38, 3.2); b.style.clipPath = `inset(0 ${100 - 100 * outCubic((lt - ts) / .5)}% 0 0)`; strike.style.width = sa * A.length * .42 * outCubic((lt - ts + .15) / .3) + 'px';
      a.style.color = lt > ts + .3 ? '#B6B4B0' : '#100C0C';
    } };
  }

  // ---- form : genuine-student answers typed out ----
  function form(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [0, 90] }), P = sc.p, n = P.prompts.length;
    h('div', 'dots3', null, L.c, '<i></i><i></i><i></i>'); lbl(L.c, P.title, { left: '40px', top: '74px' });
    const rows = P.prompts.map((p, i) => { const r = T(L.c, '', { left: '34px', top: 124 + i * 150 + 'px', width: '510px', height: '130px', background: '#FCFCFC' }, 'row'); T(r, p, { left: '18px', top: '12px', font: '700 28px var(--sans)' }); const a = T(r, '', { left: '18px', top: '62px', width: '470px', font: '500 22px/1.35 var(--mono)', color: '#4a4844' }); return { r, a, txt: P.answers[i] }; });
    lbl(R.c, '// examiner checks', { left: '40px', top: '30px' });
    const ch = P.prompts.map((p, i) => { const r = T(R.c, '', { left: '40px', top: 100 + i * 120 + 'px', width: '500px', height: '94px', background: '#FCFCFC' }, 'row'); const b = mark(r, 'ok', { left: '16px', top: '16px' }); T(r, ['Australia', 'Course', 'Future'][i] + ' <span style="color:var(--red)">why?</span>', { left: '88px', top: '28px', font: '700 34px var(--sans)' }); return { r, b }; });
    const st = T(R.c, 'GENUINE', { left: '40px', top: '480px', font: '700 40px var(--mono)', color: 'var(--red)', border: '4px solid var(--red)', padding: '8px 20px', borderRadius: '12px', transformOrigin: '0 50%' });
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      rows.forEach((x, i) => { const t0 = revealAt(i, n, dur); pop(x.r, lt, t0 - .2, 0, -40); const k = clamp((lt - t0) / (dur * .75 / n * .7)); x.a.textContent = x.txt.slice(0, Math.floor(k * x.txt.length)) + (k < 1 && lt > t0 ? '▌' : ''); });
      ch.forEach((c, i) => { const t0 = revealAt(i, n, dur) + dur * .75 / n * .75; pop(c.r, lt, t0, 0, 40); c.b.style.transform = `scale(${spring((lt - t0 - .2) / .35)})`; });
      const t1 = revealAt(n, n, dur) - .1, k = spring((lt - t1) / .35); st.style.opacity = clamp((lt - t1) * 8); st.style.transform = `rotate(${-5 + Math.sin(lt * 5)}deg) scale(${1.6 - .6 * k})`;
    } };
  }

  // ---- stamp : struck-through red flags + big stamp ----
  function stamp(root, sc) { sc.p.mark = sc.p.mark || 'x'; return checklist(root, sc); }

  // ---- target : arrow hits the bullseye ----
  function target(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [90, 0] }), P = sc.p;
    const svg = svgIn(L.c, L.z, '0 0 580 600', `<g transform="translate(290 310)">${[230, 170, 110, 50].map((r, i) => `<circle r="${r}" fill="${i % 2 ? '#FC381C' : '#FCFCFC'}" ${STK}/>`).join('')}</g><g id="arrow"><path d="M290 310 L520 80" ${STK} stroke-width="9"/><path d="M520 80 l-8 -34 l-26 30 Z M500 100 l-8 -34" ${STK} fill="#1F6F6B"/></g><circle id="hit" cx="290" cy="310" r="0" fill="none" stroke="#36D881" stroke-width="8"/>`);
    const arrow = svg.querySelector('#arrow'), hit = svg.querySelector('#hit');
    lbl(R.c, '// aim', { left: '40px', top: '34px' }); T(R.c, P.label, { left: '0', right: '0', top: '150px', textAlign: 'center', font: '400 130px/1 var(--cond)', color: 'var(--red)' });
    T(R.c, P.sub, { left: '40px', right: '40px', top: '310px', textAlign: 'center', font: '500 28px/1.4 var(--mono)', color: 'var(--grey)' });
    const chk = icon(R.c, 'check', 120, { left: '230px', top: '440px' });
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      const k = outCubic((lt - .5) / .7); arrow.setAttribute('transform', `translate(${(1 - k) * 260} ${-(1 - k) * 260})`); arrow.style.opacity = clamp((lt - .5) * 6);
      hit.setAttribute('r', lt > 1.2 ? 40 + 120 * clamp((lt - 1.2) / .6) : 0); hit.setAttribute('opacity', clamp(1 - (lt - 1.2) / .6));
      chk.style.transform = `scale(${spring((lt - 1.5) / .4)})`;
    } };
  }

  // ---- calendar : year flips, chips float in ----
  function calendar(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [90, 0] }), P = sc.p;
    const svg = svgIn(L.c, L.z, '0 0 580 600', `<g transform="translate(90 90)"><rect width="400" height="420" rx="34" fill="#FCFCFC" ${STK}/><path d="M0 40 a34 34 0 0 1 34 -34 h332 a34 34 0 0 1 34 34 v74 h-400 Z" fill="#FC381C" ${STK}/><text x="200" y="88" text-anchor="middle" ${MONO} font-weight="700" font-size="44" fill="#fff" letter-spacing="8">YEAR</text><circle cx="90" cy="4" r="14" fill="#120E0A"/><circle cx="310" cy="4" r="14" fill="#120E0A"/><g id="yr"><text id="yrt" x="200" y="300" text-anchor="middle" ${SANS} font-weight="700" font-size="150" fill="#100C0C" letter-spacing="-4">${P.from_}</text></g></g>`);
    const yr = svg.querySelector('#yr'), yrt = svg.querySelector('#yrt');
    lbl(R.c, '// what changes', { left: '40px', top: '34px' });
    const ch = P.chips.map((t, i) => { const c = T(R.c, t, { left: '40px', top: 130 + i * 150 + 'px', font: '700 50px/1 var(--sans)', background: i ? '#FC381C' : '#EDEBE6', color: i ? '#fff' : '#100C0C', border: '4px solid #120E0A', borderRadius: '999px', padding: '24px 38px', whiteSpace: 'nowrap' }); return c; });
    T(R.c, 'NEW RULES', { left: '40px', top: '470px', font: '400 100px/1 var(--cond)', color: 'var(--red)' });
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      const f = clamp((lt - 1.1) / .5), sy = f < .5 ? 1 - f * 2 : (f - .5) * 2; yrt.textContent = f < .5 ? P.from_ : P.to; yrt.setAttribute('fill', f >= .5 ? '#FC381C' : '#100C0C'); yr.setAttribute('transform', `translate(0 230) scale(1 ${Math.max(.02, sy)}) translate(0 -230)`);
      ch.forEach((c, i) => pop(c, lt, .9 + i * .9, 30, 40));
    } };
  }

  // ---- timeline : 12 month blocks fill, flag at the end date ----
  function timeline(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 80] }), P = sc.p, n = P.months, bw = (z.w - 100 - (n - 1) * 10) / n;
    lbl(o.c, '// principal course', { left: '44px', top: '34px' });
    const bl = [...Array(n)].map((_, i) => { const b = T(o.c, '', { left: 50 + i * (bw + 10) + 'px', top: '130px', width: bw + 'px', height: '150px', background: '#EDEBE6', border: '4px solid #120E0A', borderRadius: '12px', overflow: 'hidden' }); const f = T(b, '', { left: 0, bottom: 0, right: 0, height: '0%', background: '#FC381C' }); T(b, String(i + 1), { left: 0, right: 0, bottom: '8px', textAlign: 'center', font: '600 24px var(--mono)', color: '#120E0A' }); return f; });
    const fl = icon(o.c, 'flag', 120, { left: z.w - 50 - 120 + 'px', top: '300px' });
    T(o.c, P.end, { right: '50px', top: '430px', font: '400 84px/1 var(--cond)', color: 'var(--red)' });
    T(o.c, P.note, { left: '50px', top: '330px', width: '700px', font: '700 40px/1.2 var(--sans)', letterSpacing: '-.01em' });
    T(o.c, '12 MONTHS', { left: '50px', top: '480px', font: '400 84px/1 var(--cond)' });
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3); bl.forEach((f, i) => { const t0 = .9 + i * (dur * .6 / n); f.style.height = 100 * outCubic((lt - t0) / .35) + '%'; });
      fl.style.transform = `translateY(${Math.sin(lt * 3) * 5}px) scale(${spring((lt - .6) / .5)})`;
    } };
  }

  // ---- oldnew : old rule (greyed) vs new Transfer Stream ----
  function oldnew(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [90, 0] }), P = sc.p;
    lbl(L.c, P.old[0], { left: '40px', top: '34px' }); lbl(R.c, P.new[0], { left: '40px', top: '34px', color: '#FC381C' });
    const mk = (u, rows, big) => rows.map((t, i) => { const r = T(u.c, t, { left: '40px', top: 130 + i * 160 + 'px', width: '460px', font: `700 ${big}px/1.1 var(--sans)`, letterSpacing: '-.01em', background: '#EDEBE6', border: '3px solid #120E0A', borderRadius: '16px', padding: '30px 28px' }); return r; });
    const lr = mk(L, P.old[1], 46), rr = mk(R, P.new[1], 46);
    const nw = T(R.c, 'NEW', { right: '36px', top: '26px', font: '700 30px var(--mono)', color: '#fff', background: '#FC381C', border: '4px solid #120E0A', borderRadius: '999px', padding: '8px 22px' });
    const arrow = T(root, '→', { left: zl.x + zl.w - 6 + 'px', top: zl.y + zl.h / 2 - 60 + 'px', font: '700 110px/1 var(--sans)', color: '#FC381C', zIndex: 5, textShadow: '4px 4px 0 #120E0A' });
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      lr.forEach((r, i) => pop(r, lt, .6 + i * .25, 0, -30)); rr.forEach((r, i) => { pop(r, lt, 1.4 + i * .3, 0, 30); r.style.borderColor = lt > 2 ? '#FC381C' : '#120E0A'; });
      L.u.style.filter = `grayscale(${clamp((lt - 1.6) / .4)}) opacity(${1 - .35 * clamp((lt - 1.6) / .4)})`;
      arrow.style.opacity = clamp((lt - 1.1) * 6) * (1 - clamp((lt - dur + .3) / .3)); arrow.style.transform = `translateX(${Math.sin(lt * 6) * 6}px)`;
      const k = spring((lt - 2) / .35); nw.style.transform = `scale(${k})`;
    } };
  }

  // ---- cards : university shortlist + magnifier ----
  function cards(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 80] }), P = sc.p, n = P.items.length, cw = 330, gap = (z.w - 100 - n * cw) / (n - 1);
    lbl(o.c, '// shortlist', { left: '44px', top: '34px' });
    const cs = P.items.map((t, i) => { const c = T(o.c, '', { left: 50 + i * (cw + gap) + 'px', top: '100px', width: cw + 'px', height: '330px', background: '#FCFCFC' }, 'row'); c.style.borderRadius = '26px'; c.style.borderWidth = '4px';
      icon(c, 'building', 120, { left: (cw - 120) / 2 + 'px', top: '36px' }); T(c, t, { left: 0, right: 0, top: '186px', textAlign: 'center', font: '700 36px var(--sans)' });
      [210, 150].forEach((w, j) => T(c, '', { left: (cw - w) / 2 + 'px', top: 250 + j * 26 + 'px', width: w + 'px', height: '12px', borderRadius: '6px', background: '#D8D6D1' })); return c; });
    const mg = icon(o.c, 'mag', 150, { left: '0', top: '0', zIndex: 4 });
    const chip = T(o.c, '⚠ ' + P.chip, { left: '50px', top: '480px', font: '700 40px/1 var(--sans)', background: '#F5B942', border: '4px solid #120E0A', borderRadius: '999px', padding: '20px 36px', transformOrigin: '0 50%' });
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3); cs.forEach((c, i) => pop(c, lt, .5 + i * .2, 40));
      const sweep = lt < dur * .38 ? (lt - .9) / (dur * .38 - .9) : 1, px = (i) => 50 + i * (cw + gap) + cw / 2 - 40, k = P.highlight, idx = clamp(sweep) * 2 * (n - 1) / 2 * 1;
      const target = sweep >= 1 ? px(k) : lerp(px(0), px(n - 1), (Math.sin(clamp(sweep) * Math.PI * 1.5) + 1) / 2);
      mg.style.left = target + 'px'; mg.style.top = 190 + Math.sin(lt * 3) * 8 + 'px'; mg.style.opacity = clamp((lt - .8) * 4);
      cs.forEach((c, i) => { const on = sweep >= 1 && i === k; c.style.borderColor = on ? '#36D881' : '#120E0A'; c.style.borderWidth = on ? '8px' : '4px'; });
      const t0 = dur * .55; chip.style.opacity = clamp((lt - t0) * 6); chip.style.transform = `scale(${spring((lt - t0) / .4)}) rotate(${Math.sin(lt * 4) * .8}deg)`;
    } };
  }

  // ---- bars : graduate-visa stay durations ----
  function bars(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [-80, 0] }), P = sc.p, n = P.rows.length, bx = 400, bwMax = z.w - bx - 200;
    lbl(o.c, '// ' + P.title, { left: '44px', top: '34px', fontSize: '22px' });
    const rows = P.rows.map(([t, yv], i) => { const y = 100 + i * 128, g = T(o.c, '', { left: '0', top: y + 'px', width: z.w + 'px', height: '100px' });
      T(g, t, { left: '44px', top: '26px', font: '700 36px var(--sans)', whiteSpace: 'nowrap' });
      const tr = T(g, '', { left: bx + 'px', top: '14px', width: bwMax + 'px', height: '72px', background: '#EDEBE6', border: '4px solid #120E0A', borderRadius: '999px', overflow: 'hidden' }); const f = T(tr, '', { left: 0, top: 0, bottom: 0, width: '0px', background: 'repeating-linear-gradient(115deg,#1F6F6B 0 18px,#2A8A85 18px 36px)' });
      const v = T(g, '', { left: bx + bwMax + 20 + 'px', top: '12px', font: '400 70px/1 var(--cond)', color: 'var(--red)' }); return { g, f, v, yv }; });
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3);
      rows.forEach((r, i) => { const t0 = revealAt(i, n, dur) + .2, k = outCubic((lt - t0) / .7); pop(r.g, lt, t0 - .2, 0, -40); r.f.style.width = (bwMax - 8) * (r.yv / 4) * k + 'px'; r.f.style.backgroundPosition = -lt * 60 + 'px 0'; r.v.textContent = k > .02 ? Math.round(r.yv * k * 10) / 10 + ' yr' : ''; });
    } };
  }

  // ---- paths : with a plan vs without ----
  function paths(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 80] }), P = sc.p;
    const svg = svgIn(o.c, z, '0 0 1200 640', `<text x="44" y="64" ${MONO} font-size="24" fill="#86847E">// two paths</text>
      <circle cx="150" cy="340" r="52" fill="#FCFCFC" ${STK}/><text x="150" y="350" text-anchor="middle" ${SANS} font-weight="700" font-size="30">YOU</text>
      <path id="pa" d="M200 320 C360 320 380 160 560 160 H900" fill="none" stroke="#36D881" stroke-width="14" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="900"/>
      <path id="pb" d="M200 360 C360 360 380 500 560 500 H760 l40 30 l30 -50 l30 70 l30 -40 l30 50" fill="none" stroke="#FC381C" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1000" stroke-dashoffset="1000"/>
      <g id="ga" transform="translate(930 90) scale(1.3)" opacity="0">${ICON.flag}</g><g id="gb" transform="translate(960 460) scale(1.2)" opacity="0">${ICON.cross}</g>
      <text x="540" y="120" ${MONO} font-size="26" font-weight="700" fill="#1a8a52">${P.a[0]}</text><text x="540" y="226" ${MONO} font-size="24" fill="#86847E">${P.a[1]}</text>
      <text x="460" y="570" ${MONO} font-size="26" font-weight="700" fill="#FC381C">${P.b[0]}</text><text x="460" y="606" ${MONO} font-size="24" fill="#86847E">${P.b[1]}</text>`);
    const q = (id) => svg.querySelector('#' + id);
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3);
      q('pa').setAttribute('stroke-dashoffset', 900 * (1 - inOut((lt - .7) / 1.4))); q('pb').setAttribute('stroke-dashoffset', 1000 * (1 - inOut((lt - 2.2) / 1.5)));
      const ka = spring((lt - 2) / .4), kb = spring((lt - 3.7) / .4); q('ga').setAttribute('opacity', clamp((lt - 2) * 6)); q('ga').setAttribute('transform', `translate(930 90) scale(${1.3 * ka})`);
      q('gb').setAttribute('opacity', clamp((lt - 3.7) * 6)); q('gb').setAttribute('transform', `translate(960 460) scale(${1.2 * kb})`);
    } };
  }

  // ---- brand : V-Visa logo + two support chips ----
  function brand(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 80] }), P = sc.p;
    lbl(o.c, '// study abroad, planned', { left: '44px', top: '34px' });
    const logo = h('img', null, { position: 'absolute', left: (z.w - 760) / 2 + 'px', top: '40px', width: '760px', mixBlendMode: 'multiply' }, o.c); logo.src = '../../kn/assets/vvisa-logo.png';
    const ch = P.chips.map((t, i) => icon(T(o.c, '', { left: 80 + i * 540 + 'px', top: '400px', width: '500px', height: '120px', background: '#EDEBE6', border: '4px solid #120E0A', borderRadius: '24px' }), ['globe', 'clip'][i], 70, { left: '24px', top: '22px' }).parentNode);
    P.chips.forEach((t, i) => T(ch[i], t, { left: '112px', top: '34px', font: '700 34px/1.1 var(--sans)', width: '370px' }));
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); logo.style.opacity = clamp((lt - .3) * 3); logo.style.transform = `scale(${.9 + .1 * spring((lt - .3) / .6)})`; ch.forEach((c, i) => pop(c, lt, 1.0 + i * .8, 40)); } };
  }

  // ---- equation : DREAM + PLAN = READY ----
  function equation(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 80] }), P = sc.p, cw = 300, op = 90, x0 = (z.w - (3 * cw + 2 * op)) / 2;
    lbl(o.c, '// the formula', { left: '44px', top: '34px' });
    const defs = [[P.a, 'star', '#FCFCFC'], [P.b, 'clip', '#FCFCFC'], [P.c, 'check', '#E3F6EA']], ops = ['+', '='];
    const cs = defs.map(([t, ic, bg], i) => { const c = T(o.c, '', { left: x0 + i * (cw + op) + 'px', top: '150px', width: cw + 'px', height: '340px', background: bg }, 'row'); c.style.borderRadius = '30px'; c.style.borderWidth = '5px'; icon(c, ic, 150, { left: (cw - 150) / 2 + 'px', top: '50px' }); T(c, t, { left: '8px', right: '8px', top: '220px', textAlign: 'center', font: `400 ${Math.min(80, Math.floor(280 / (t.length * .46)))}px/1.05 var(--cond)`, color: i === 2 ? '#1a8a52' : '#100C0C', whiteSpace: 'nowrap' }); return c; });
    const os = ops.map((t, i) => T(o.c, t, { left: x0 + (i + 1) * cw + i * op + 'px', width: op + 'px', top: '270px', textAlign: 'center', font: '700 90px/1 var(--sans)', color: 'var(--red)' }));
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); const ts = [.7, 1.7, 2.7]; cs.forEach((c, i) => pop(c, lt, ts[i], 40)); os.forEach((e, i) => pop(e, lt, ts[i] + .85, 0)); cs[2].style.transform += ` scale(${1 + .03 * Math.sin(lt * 5) * clamp(lt - 3)})`; } };
  }

  // ---- poll : why Australia? ----
  function poll(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [90, 0] }), P = sc.p;
    lbl(L.c, '// your answer', { left: '40px', top: '34px' });
    T(L.c, (P.q ? P.q[0] + '<br><span style="color:var(--red)">' + P.q[1] + '</span>' : 'WHY<br><span style="color:var(--red)">AUSTRALIA?</span>'), { left: '40px', top: '110px', font: `400 ${P.q ? Math.min(118, Math.floor(500 / (Math.max(P.q[0].length, P.q[1].length) * .5))) : 118}px/1.05 var(--cond)` });
    icon(L.c, 'plane', 140, { left: '40px', top: '460px' });
    const rows = P.options.map((t, i) => { const r = T(R.c, '', { left: '34px', top: 60 + i * 170 + 'px', width: '510px', height: '140px', background: '#FCFCFC' }, 'row'); r.style.borderRadius = '22px'; const d = T(r, '', { left: '24px', top: '44px', width: '44px', height: '44px', borderRadius: '50%', border: '4px solid #120E0A', background: '#fff' }); T(r, t, { left: '92px', top: '42px', font: '700 ' + (t.length > 14 ? 33 : 40) + 'px/1.1 var(--sans)', width: '400px' }); return { r, d }; });
    return { units: [L, R], update(lt, dur) { animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      const a = Math.floor(lt * 1.1) % P.options.length; rows.forEach((x, i) => { pop(x.r, lt, revealAt(i, P.options.length, dur) + .2, 0, 50); const on = lt > revealAt(P.options.length - 1, P.options.length, dur) + .6 && i === a; x.d.style.background = on ? '#FC381C' : '#fff'; x.r.style.background = on ? '#FFF1EE' : '#FCFCFC'; }); } };
  }

  // ---- endcard : logo + follow + comment bubble ----
  function endcard(root, sc) {
    const [zm, zs] = sc.graphic.zones, M = unit(root, zm, { dir: [-80, 0] }), S = unit(root, zs, { delay: .15, dir: [80, 0] });
    const logo = h('img', null, { position: 'absolute', left: '40px', top: '20px', width: '560px', mixBlendMode: 'multiply' }, M.c); logo.src = '../../kn/assets/vvisa-logo.png';
    T(M.c, 'STUDY ABROAD', { left: '50px', top: '250px', font: '400 130px/1 var(--cond)' });
    const sm = T(M.c, 'SMART', { left: '50px', top: '380px', font: '400 150px/1 var(--cond)', color: 'var(--red)' }), nt = T(M.c, 'not blind', { left: '470px', top: '420px', font: 'italic 400 96px/1 var(--serif)', color: '#86847E' });
    const btn = T(M.c, 'FOLLOW V-VISA', { right: '40px', top: '40px', font: '700 36px/1 var(--sans)', background: '#FC381C', color: '#fff', border: '4px solid #120E0A', borderRadius: '999px', padding: '22px 36px' });
    lbl(S.c, '// comments', { left: '36px', top: '28px' });
    const bub = T(S.c, 'Comment your answer ↓', { left: '36px', top: '86px', font: '700 40px/1.15 var(--sans)', background: '#EDEBE6', border: '4px solid #120E0A', borderRadius: '30px 30px 30px 6px', padding: '22px 30px', width: '470px', transformOrigin: '0 100%' });
    const dots = T(S.c, '<i></i><i></i><i></i>', { left: '36px', top: '190px', display: 'flex', gap: '10px' }); [...dots.children].forEach((d) => Object.assign(d.style, { width: '16px', height: '16px', borderRadius: '50%', background: '#86847E', display: 'block' }));
    return { units: [M, S], update(lt, dur) { animUnit(M, lt, dur, .5, .3); animUnit(S, lt, dur, .5, .3);
      sm.style.transform = `scale(${1 + .03 * Math.sin(lt * 4)})`; sm.style.transformOrigin = '0 50%'; nt.style.opacity = clamp((lt - 1.4) * 4);
      const k = spring((lt - 1.1) / .4); bub.style.transform = `scale(${k})`; bub.style.opacity = clamp((lt - 1.1) * 6);
      btn.style.transform = `scale(${1 + (lt > 2.4 ? .05 * Math.sin(lt * 6) : 0)})`; btn.style.opacity = clamp((lt - 2) * 4);
      [...dots.children].forEach((d, i) => { d.style.opacity = lt > 1.8 ? .3 + .7 * clamp(Math.sin(lt * 7 - i * 1.1)) : 0; }); } };
  }


  // ---------- templates added for the 8-minute video ----------
  const inr = (n) => { const x = String(Math.round(n)); if (x.length <= 3) return x; return x.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ',') + ',' + x.slice(-3); };

  // ---- stat : one huge number / word with trend arrow ----
  function stat(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 90] }), P = sc.p, str = P.text || ((P.prefix || '') + (P.indian ? inr(P.to) : Math.round(P.to).toLocaleString('en-US')) + (P.suffix || ''));
    lbl(o.c, '// ' + P.label, { left: '48px', top: '36px' });
    const size = fit(str, z.w - 380, 330, .47), big = T(o.c, str, { left: '48px', top: (z.h - size) / 2 - 40 + 'px', font: `400 ${size}px/1 var(--cond)`, color: P.color || 'var(--red)', whiteSpace: 'nowrap', textShadow: '8px 8px 0 #120E0A', transformOrigin: '0 50%' });
    T(o.c, P.sub || '', { left: '52px', bottom: '44px', width: z.w - 400 + 'px', font: '600 34px/1.25 var(--sans)', color: '#4a4844' });
    const tr = P.trend && P.trend !== 'flat' ? icon(o.c, P.trend, 230, { right: '70px', top: '110px' }) : P.icon ? icon(o.c, P.icon, 230, { right: '70px', top: '110px' }) : null;
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .5, .3);
      if (!P.text) { const k = inOut((lt - .45) / Math.min(1.4, dur * .4)); big.textContent = (P.prefix || '') + (P.indian ? inr(P.to * k) : Math.round(P.to * k).toLocaleString('en-US')) + (P.suffix || ''); }
      const k2 = spring((lt - .35) / .5); big.style.transform = `scale(${P.text ? .6 + .4 * k2 : 1}) rotate(${P.text ? (1 - k2) * -4 : 0}deg)`; big.style.opacity = clamp((lt - .3) * 6);
      if (tr) { const q = spring((lt - .9) / .5); const bob = P.trend === 'up' ? -1 : 1; tr.style.opacity = clamp((lt - .9) * 6); tr.style.transform = `translateY(${(1 - q) * -60 * bob + Math.sin(lt * 4) * 8 * bob}px) scale(${.5 + .5 * q})`; }
    } };
  }

  // ---- countries : rows with trend arrows ----
  function countries(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [-80, 0] }), P = sc.p, n = P.rows.length, rh = Math.min(150, (z.h - 130) / n - 16);
    lbl(o.c, '// ' + (P.title || 'destinations'), { left: '44px', top: '34px' });
    const rows = P.rows.map(([name, note, tr], i) => { const r = T(o.c, '', { left: '44px', top: 96 + i * (rh + 16) + 'px', width: z.w - 98 + 'px', height: rh + 'px', background: '#FCFCFC' }, 'row'); r.style.borderRadius = '22px';
      T(r, name, { left: '30px', top: rh / 2 - 34 + 'px', font: '700 56px/68px var(--sans)', letterSpacing: '-.02em' }); T(r, note, { left: '420px', top: rh / 2 - 18 + 'px', font: '500 28px/36px var(--mono)', color: 'var(--grey)' });
      const a = icon(r, tr === 'up' ? 'up' : tr === 'down' ? 'down' : 'star', rh - 40, { right: '30px', top: '20px' }); return { r, a, tr }; });
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); rows.forEach((x, i) => { const t0 = revealAt(i, rows.length, dur); pop(x.r, lt, t0, 0, -60); const k = spring((lt - t0 - .25) / .4); x.a.style.transform = `translateY(${(1 - k) * (x.tr === 'up' ? 40 : -40) + Math.sin(lt * 4 + i) * 4}px) scale(${.4 + .6 * k})`; x.a.style.opacity = clamp((lt - t0 - .2) * 6); }); } };
  }

  // ---- cta : subscribe button + ringing bell / next-video card ----
  function cta(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 90] }), P = sc.p;
    lbl(o.c, '// ' + (P.kind === 'video' ? 'watch next' : 'quick ask'), { left: '48px', top: '34px' });
    let btn, bell, thumb;
    if (P.kind === 'video') {
      thumb = T(o.c, '', { left: '60px', top: '110px', width: '640px', height: '360px', background: '#181818', border: '5px solid #120E0A', borderRadius: '28px', overflow: 'hidden' }); icon(thumb, 'play', 190, { left: '225px', top: '85px' }); T(thumb, '', { left: '0', bottom: 0, height: '14px', width: '36%', background: '#FC381C' });
      T(o.c, P.title, { left: '740px', top: '140px', width: '400px', font: '700 54px/1.1 var(--sans)', letterSpacing: '-.02em' }); T(o.c, P.sub, { left: '740px', top: '360px', width: '400px', font: '500 28px/1.3 var(--mono)', color: 'var(--grey)' });
      btn = T(o.c, 'WATCH NEXT →', { left: '60px', top: '520px', font: '700 44px/1 var(--sans)', background: '#FC381C', color: '#fff', border: '5px solid #120E0A', borderRadius: '999px', padding: '22px 44px', transformOrigin: '0 50%' });
    } else {
      btn = T(o.c, 'SUBSCRIBE', { left: '80px', top: '190px', font: '700 120px/1 var(--sans)', letterSpacing: '-.02em', background: P.dark ? '#181818' : '#FC381C', color: '#fff', border: '6px solid #120E0A', borderRadius: '999px', padding: '40px 80px', transformOrigin: '0 50%', boxShadow: '10px 10px 0 #120E0A' });
      bell = icon(o.c, 'bell', 220, { left: '800px', top: '60px', transformOrigin: '50% 10%' });
      T(o.c, P.title || 'don\'t forget', { left: '84px', top: '420px', width: '1000px', font: '700 52px/1.15 var(--sans)', letterSpacing: '-.01em' }); T(o.c, P.sub || '', { left: '86px', top: '540px', font: '500 28px var(--mono)', color: 'var(--grey)' });
    }
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); const k = spring((lt - .5) / .45); btn.style.transform = `scale(${(.3 + .7 * k) * (1 + (lt > 1.2 ? .04 * Math.sin(lt * 7) : 0))})`; btn.style.opacity = clamp((lt - .5) * 6);
      if (bell) { const w = clamp((lt - 1.2) / 1.6); bell.style.transform = `rotate(${Math.sin(lt * 16) * 22 * (1 - w * .3) * (lt > 1.2 ? 1 : 0)}deg) scale(${spring((lt - .9) / .5)})`; }
      if (thumb) thumb.style.transform = `scale(${.9 + .1 * spring((lt - .3) / .5)})`; } };
  }

  // ---- scale : balance, the heavier side wins ----
  function scale(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 90] }), P = sc.p, dir = P.win === 'left' ? -1 : 1;
    const svg = svgIn(o.c, z, '0 0 1200 640', `<text x="44" y="60" ${MONO} font-size="24" fill="#86847E">// weigh it</text><path d="M600 170 V560 M470 560 H730" ${STK} stroke-width="14" fill="none"/><circle cx="600" cy="170" r="22" fill="#FC381C" ${STK}/><g id="beam"><path d="M270 170 H930" ${STK} stroke-width="16" fill="none"/></g>
      <g id="sl"><path id="ls1" d="" ${STK} stroke-width="5" fill="none"/><path id="ls2" d="" ${STK} stroke-width="5" fill="none"/></g><g id="sr"><path id="rs1" d="" ${STK} stroke-width="5" fill="none"/><path id="rs2" d="" ${STK} stroke-width="5" fill="none"/></g>`);
    const mk = (txt, col) => { const e = T(o.c, txt, { width: '340px', height: '150px', boxSizing: 'border-box', background: col, border: '5px solid #120E0A', borderRadius: '24px', font: '700 38px/1.1 var(--sans)', display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '10px', letterSpacing: '-.01em' }); return e; };
    const L = mk(P.left, '#EDEBE6'), Rr = mk(P.right, '#E3F6EA'), beam = svg.querySelector('#beam'), g = (id) => svg.querySelector('#' + id);
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3);
      const th = dir * 13 * (spring((lt - 1.1) / .8) * 1.0) * Math.PI / 180 + Math.sin(lt * 2) * .015, c = Math.cos(th), sn = Math.sin(th), ex = 330;
      beam.setAttribute('transform', `rotate(${th * 180 / Math.PI} 600 170)`);
      const lx = 600 - ex * c, ly = 170 - ex * sn, rx = 600 + ex * c, ry = 170 + ex * sn;
      g('ls1').setAttribute('d', `M${lx} ${ly} L${lx - 110} ${ly + 150}`); g('ls2').setAttribute('d', `M${lx} ${ly} L${lx + 110} ${ly + 150}`); g('rs1').setAttribute('d', `M${rx} ${ry} L${rx - 110} ${ry + 150}`); g('rs2').setAttribute('d', `M${rx} ${ry} L${rx + 110} ${ry + 150}`);
      L.style.left = lx - 170 - 5 + 'px'; L.style.top = ly + 150 + 'px'; Rr.style.left = rx - 170 - 5 + 'px'; Rr.style.top = ry + 150 + 'px';
      pop(L, lt, .5, 30); pop(Rr, lt, .8, 30); L.style.transform += ` scale(${1})`; } };
  }

  // ---- quote : big sentence, words pop one by one, key phrase in red italic ----
  function quote(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 90] }), P = sc.p;
    lbl(o.c, '// ' + (P.label || 'remember'), { left: '200px', top: '36px' });
    T(o.c, '“', { left: '40px', top: '40px', font: '400 300px/1 var(--cond)', color: 'var(--red)', opacity: .9 });
    const size = P.text.length > 46 ? 74 : 92, box = T(o.c, '', { left: '70px', top: '210px', width: z.w - 140 + 'px', font: `700 ${size}px/1.12 var(--sans)`, letterSpacing: '-.02em' });
    const words = P.text.split(' ').map((w) => { const red = P.hl && P.hl.toLowerCase().split(' ').includes(w.replace(/[.,?!:]/g, '').toLowerCase()); const e = h('span', null, { display: 'inline-block', marginRight: '.28em', opacity: 0, color: red ? 'var(--red)' : '#100C0C', fontFamily: red ? 'var(--serif)' : '', fontStyle: red ? 'italic' : '', fontWeight: red ? 400 : '', fontSize: red ? '1.12em' : '' }, box, w); return e; });
    if (P.sub) lbl(o.c, P.sub, { left: '72px', bottom: '40px', font: '500 28px var(--mono)' });
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); const per = Math.min(.28, (dur * .6) / words.length); words.forEach((e, i) => { const t0 = .5 + i * per, k = spring((lt - t0) / .35); e.style.opacity = clamp((lt - t0) * 8); e.style.transform = `translateY(${(1 - k) * 30}px) scale(${.8 + .2 * k})`; }); } };
  }

  // ---- tiles : icon grid ----
  function tiles(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [0, 90] }), P = sc.p, n = P.items.length, cols = n <= 3 ? n : n === 4 ? 2 : 3, rows = Math.ceil(n / cols), gap = 24;
    lbl(o.c, '// ' + (P.title || 'what matters'), { left: '44px', top: '34px' });
    const tw = (z.w - 88 - (cols - 1) * gap) / cols, th = Math.min(440, (z.h - 120 - (rows - 1) * gap) / rows);
    const ts = P.items.map(([t, ic], i) => { const c = T(o.c, '', { left: 44 + (i % cols) * (tw + gap) + 'px', top: 96 + Math.floor(i / cols) * (th + gap) + 'px', width: tw + 'px', height: th + 'px', background: '#FCFCFC' }, 'row'); c.style.borderRadius = '26px'; c.style.borderWidth = '4px';
      const isz = Math.min(150, th * .45); icon(c, ic, isz, { left: (tw - isz) / 2 + 'px', top: th * .1 + 'px' }); T(c, t, { left: '12px', right: '12px', top: th * .1 + isz + 16 + 'px', textAlign: 'center', font: `700 ${Math.min(42, Math.floor((tw - 30) / (Math.max(...t.split(' ').map((w) => w.length)) * .62)))}px/1.1 var(--sans)`, letterSpacing: '-.01em' }); return c; });
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); ts.forEach((c, i) => { const t0 = revealAt(i, n, dur); const k = spring((lt - t0) / .45); c.style.opacity = clamp((lt - t0) * 6); c.style.transform = `scale(${.5 + .5 * k}) rotate(${(1 - k) * (i % 2 ? 6 : -6)}deg)`; }); } };
  }

  // ---- gauge : semicircle meter ----
  function gauge(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [-80, 0] }), P = sc.p;
    lbl(o.c, '// ' + P.label, { left: '48px', top: '34px' });
    const arc = (a0, a1, col) => { const r = 250, cx = 380, cy = 470, f = (a) => [cx + r * Math.cos(Math.PI * (1 - a)), cy - r * Math.sin(Math.PI * (1 - a))]; const [x0, y0] = f(a0), [x1, y1] = f(a1); return `<path d="M${x0} ${y0} A${r} ${r} 0 0 1 ${x1} ${y1}" fill="none" stroke="${col}" stroke-width="64" stroke-linecap="butt"/>`; };
    const svg = svgIn(o.c, { w: 800, h: z.h }, `0 0 800 ${z.h}`, `${arc(0, .34, '#36D881')}${arc(.34, .67, '#F5B942')}${arc(.67, 1, '#FC381C')}<circle cx="380" cy="470" r="266" fill="none" ${STK} stroke-width="4" opacity=".0"/><g id="needle"><path d="M380 470 L150 470" ${STK} stroke-width="14" fill="none"/><circle cx="380" cy="470" r="30" fill="#120E0A"/></g>`);
    const nd = svg.querySelector('#needle');
    T(o.c, P.tag, { left: '780px', top: '120px', font: `400 ${fit(P.tag, 380, 210, .46)}px/1 var(--cond)`, color: 'var(--red)', textShadow: '6px 6px 0 #120E0A', whiteSpace: 'nowrap' });
    T(o.c, P.sub || '', { left: '784px', top: '400px', width: '360px', font: '600 32px/1.25 var(--sans)', color: '#4a4844' });
    return { units: [o], update(lt, dur) { animUnit(o, lt, dur, .5, .3); const k = spring((lt - .7) / .9); const a = Math.PI * (P.level * k) + Math.sin(lt * 9) * .02 * k; nd.setAttribute('transform', `rotate(${a * 180 / Math.PI} 380 470)`); } };
  }

  // ---- docs : paper stack + big label ----
  function docs(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [90, 0] }), P = sc.p;
    const ds = P.docs.map((t, i) => { const d = T(L.c, '', { left: '90px', top: '90px', width: '400px', height: '440px', background: '#FCFCFC', border: '4px solid #120E0A', borderRadius: '14px', transformOrigin: '50% 100%' }); icon(d, 'doc', 90, { left: '20px', top: '16px' }); T(d, t, { left: '24px', top: '130px', width: '350px', font: '700 40px/1.1 var(--sans)' }); [250, 310, 370].forEach((y, j) => T(d, '', { left: '24px', top: y + 'px', width: [330, 270, 200][j] + 'px', height: '14px', borderRadius: '7px', background: '#D8D6D1' })); return d; });
    lbl(R.c, '// key document', { left: '40px', top: '34px' });
    T(R.c, P.big, { left: '40px', top: '130px', font: `400 ${fit(P.big, 500, 210, .46)}px/1 var(--cond)`, color: 'var(--red)', textShadow: '6px 6px 0 #120E0A' }); T(R.c, P.sub, { left: '44px', top: '370px', width: '490px', font: '600 34px/1.25 var(--sans)' });
    const ok = icon(R.c, 'check', 110, { left: '44px', top: '460px' });
    return { units: [L, R], update(lt, dur) { animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3); const n = ds.length; ds.forEach((d, i) => { const k = spring((lt - .5 - i * .45) / .5); d.style.opacity = clamp((lt - .5 - i * .45) * 6); d.style.transform = `translate(${(i - (n - 1) / 2) * 38 * k}px,${(1 - k) * 60 - i * 6 * k}px) rotate(${(i - (n - 1) / 2) * 6 * k}deg)`; }); ok.style.transform = `scale(${spring((lt - 1.6) / .4)})`; } };
  }

  window.TEMPLATES_KN = { checklist, flow, steps, compare, question, progress, bigword, form, stamp, target, calendar, timeline, oldnew, cards, bars, paths, brand, equation, poll, endcard, stat, countries, cta, scale, quote, tiles, gauge, docs };
})();
