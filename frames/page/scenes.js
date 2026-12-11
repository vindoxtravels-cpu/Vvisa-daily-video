'use strict';
// Scenes 3-12. Uses helpers from app.js (h, unit, animUnit, spring, clamp, lerp, inOut, outCubic, NS) resolved at call time.
(function () {
  const T = (p, html, css, cls) => h('div', cls || '', { position: 'absolute', ...css }, p, html);
  const svgIn = (parent, z, vb, inner) => { const s = document.createElementNS(NS, 'svg'); s.setAttribute('viewBox', vb); Object.assign(s.style, { position: 'absolute', left: '-5px', top: '-5px', width: z.w + 'px', height: z.h + 'px' }); s.innerHTML = inner; parent.appendChild(s); return s; };
  const pop = (el, lt, t0, dy = 30, dx = 0) => { const k = spring((lt - t0) / .45); el.style.opacity = clamp((lt - t0) * 6); el.style.transform = `translate(${(1 - k) * dx}px,${(1 - k) * dy}px)`; };
  const press = (lt, t0) => 1 + .08 * Math.sin(clamp((lt - t0) / .4) * Math.PI);
  const STK = 'stroke="#120E0A" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"';
  const MONO = 'font-family="JetBrains Mono,Menlo,monospace"', SANS = 'font-family="Space Grotesk,Avenir Next,Arial,sans-serif"';
  const bannerChip = (root, z, big, small, delay = 0) => { const o = unit(root, z, { delay, dir: [80, 0], cls: '' }); o.c.style.background = '#181818'; return o; };

  // ---- 3 : living costs  (banner + bank-statement card) ----
  function scene3(root, sc) {
    const [zb, zc] = sc.graphic.zones, B = unit(root, zb, { dir: [90, 0] }), C = unit(root, zc, { delay: .12, dir: [-80, 0] });
    B.c.style.background = '#181818'; B.c.style.borderColor = '#120E0A';
    T(B.c, '12-MONTH LIVING COSTS', { left: '44px', top: '40px', font: '500 26px var(--mono)', color: '#B6B4B0', letterSpacing: '.08em' });
    const num = T(B.c, 'AUD 0', { left: '44px', top: '92px', font: '700 104px/1 var(--sans)', color: '#FCFCFC', letterSpacing: '-.03em' });
    T(B.c, 'showable funds · per student', { left: '44px', top: '196px', font: '500 24px var(--mono)', color: '#86847E' });
    T(C.c, 'bank_statement.pdf', { left: '40px', top: '30px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const items = [['Opening balance', '+ 29,710'], ['Savings · term deposit', '+ 18,000'], ['Family transfer', '+ 11,710']];
    const rows = items.map(([a, b], i) => { const r = T(C.c, '', { left: '40px', top: 84 + i * 66 + 'px', width: '772px', height: '50px' }, 'row'); T(r, a, { left: '18px', top: '12px', font: '600 26px var(--sans)' }); T(r, b, { right: '18px', top: '12px', font: '600 26px var(--mono)', color: '#1a8a52' }); return r; });
    T(C.c, 'FUNDS READY', { left: '40px', top: '300px', font: '500 22px var(--mono)', color: 'var(--grey)' });
    const bar = T(C.c, '<i></i>', { left: '40px', top: '336px', width: '772px', height: '44px' }, 'bar'), fill = bar.firstChild;
    fill.style.background = 'repeating-linear-gradient(115deg,#FC381C 0 18px,#FF6A52 18 36px)'; fill.style.backgroundSize = '200% 100%';
    const foot = ['+ course fees', '+ travel costs'].map((t, i) => { const r = T(C.c, '', { left: '40px', top: 420 + i * 70 + 'px', width: '772px', height: '54px', background: '#FCFCFC', borderStyle: 'dashed' }, 'row'); T(r, t, { left: '18px', top: '13px', font: '600 26px var(--mono)', color: 'var(--grey)' }); T(r, 'added on top', { right: '18px', top: '15px', font: '500 22px var(--mono)', color: 'var(--red)' }); return r; });
    const stamp = T(C.c, 'SEPARATE', { right: '40px', top: '545px', font: '700 24px var(--mono)', color: 'var(--red)', border: '3px solid var(--red)', padding: '6px 14px', borderRadius: '10px', transformOrigin: '100% 50%' });
    return { units: [B, C], update(lt, dur) {
      animUnit(B, lt, dur, .5, .3); animUnit(C, lt, dur, .5, .3);
      num.textContent = 'AUD ' + Math.round(29710 * inOut((lt - .4) / 1.3)).toLocaleString('en-US');
      rows.forEach((r, i) => pop(r, lt, .5 + i * .16, 0, -40));
      fill.style.width = 100 * inOut((lt - .9) / 1.3) + '%';
      foot.forEach((r, i) => pop(r, lt, 2.2 + i * .35, -30));
      const k = spring((lt - 3.2) / .35); stamp.style.opacity = clamp((lt - 3.2) * 8); stamp.style.transform = `rotate(${-6 + Math.sin(lt * 5) * 1.5}deg) scale(${1.6 - .6 * k + (lt > 3.6 ? .04 * Math.sin(lt * 6) : 0)})`;
      fill.style.backgroundPosition = (-lt * 90) + 'px 0';
      rows.forEach((r2, i) => { const g = clamp(1 - Math.abs(((lt * 1.1 - i * .25) % 2) - .3) * 3); r2.style.background = `rgb(${237 + 18 * g},${235 + 14 * g},${230 - 20 * g})`; });
      num.style.transform = `translateY(${Math.sin(lt * 2.2) * 3}px)`;
    } };
  }

  // ---- 4 : health cover (triptych) ----
  function scene4(root, sc) {
    const us = sc.graphic.zones.map((z, i) => unit(root, z, { delay: i * .14, dir: [0, 80] })), [a, b, c] = us;
    T(a.c, '// oshc', { left: '34px', top: '30px', font: '500 22px var(--mono)', color: 'var(--grey)' });
    const shield = svgIn(a.c, a.z, '0 0 380 520', `<circle id="ring" cx="190" cy="250" r="150" fill="none" stroke="#1F6F6B" stroke-width="5" opacity="0"/><g id="sh" transform="translate(190 250)"><path d="M0 -150 L120 -105 V10 C120 90 60 135 0 160 C-60 135 -120 90 -120 10 V-105 Z" fill="#1F6F6B" ${STK} stroke-width="6"/><path d="M0 -118 L92 -84 V8 C92 70 46 106 0 126 Z" fill="#2A8A85" opacity=".6"/><rect id="pl1" x="-14" y="-62" width="28" height="104" rx="6" fill="#FCFCFC" ${STK}/><rect id="pl2" x="-52" y="-24" width="104" height="28" rx="6" fill="#FCFCFC" ${STK}/></g>`).querySelector('#sh');
    const ring = a.c.querySelector('#ring');
    T(a.c, 'OSHC', { left: '0', right: '0', top: '392px', textAlign: 'center', font: '700 56px var(--sans)' });
    T(a.c, 'health cover', { left: '0', right: '0', top: '456px', textAlign: 'center', font: '500 24px var(--mono)', color: 'var(--grey)' });
    T(b.c, '// duration', { left: '34px', top: '30px', font: '500 22px var(--mono)', color: 'var(--grey)' });
    const months = [...Array(8)].map((_, i) => T(b.c, '', { left: '44px', top: 100 + i * 36 + 'px', width: '292px', height: '28px', borderRadius: '8px', background: 'var(--red)', border: '3px solid #120E0A', transformOrigin: '0 50%' }));
    T(b.c, 'arrive', { left: '44px', top: '386px', font: '500 22px var(--mono)', color: 'var(--grey)' }); T(b.c, 'leave', { right: '44px', top: '386px', font: '500 22px var(--mono)', color: 'var(--grey)' });
    T(b.c, 'WHOLE STAY', { left: '0', right: '0', top: '410px', textAlign: 'center', font: '700 44px var(--sans)' });
    T(b.c, 'start → finish', { left: '0', right: '0', top: '466px', textAlign: 'center', font: '500 24px var(--mono)', color: 'var(--grey)' });
    T(c.c, '// exceptions', { left: '34px', top: '30px', font: '500 22px var(--mono)', color: 'var(--grey)' });
    const tick = svgIn(c.c, c.z, '0 0 380 520', `<circle cx="190" cy="240" r="110" fill="#36D881" ${STK} stroke-width="6"/><path id="ck" d="M138 244 L176 284 L246 196" fill="none" ${STK} stroke-width="16" stroke-dasharray="190" stroke-dashoffset="190"/>`).querySelector('#ck');
    T(c.c, 'unless exempt', { left: '0', right: '0', top: '392px', textAlign: 'center', font: '700 40px var(--sans)' });
    T(c.c, 'check your visa', { left: '0', right: '0', top: '450px', textAlign: 'center', font: '500 24px var(--mono)', color: 'var(--grey)' });
    return { units: us, update(lt, dur) {
      us.forEach((o) => animUnit(o, lt, dur, .5, .3));
      const k = spring((lt - .55) / .5); shield.setAttribute('transform', `translate(190 250) scale(${(.6 + .4 * k) * (1 + (lt > 1.2 ? .035 * Math.sin(lt * 4) : 0))})`);
      const rp = (lt * .9) % 1; ring.setAttribute('r', 120 + 60 * rp); ring.setAttribute('opacity', lt > 1 ? .5 * (1 - rp) : 0);
      months.forEach((m, i) => { const q = clamp((lt - .8 - i * .12) / .3); const w = lt > 2 ? clamp(1 - Math.abs(((lt * 5) % 12) - i - 2) / 2) : 0; m.style.transform = `scaleX(${outCubic(q)})`; m.style.opacity = clamp(q * 4); m.style.background = `rgb(252,${56 + 120 * w},${28 + 120 * w})`; });
      tick.setAttribute('stroke-dashoffset', 190 * (1 - clamp((lt - 1.5) / .4))); tick.parentNode.style.transformOrigin = '190px 240px'; tick.parentNode.style.transform = `scale(${1 + (lt > 2 ? .03 * Math.sin(lt * 4) : 0)})`;
    } };
  }

  // ---- 5 : no hard cap (stack + chip) ----
  function scene5(root, sc) {
    const [zt, zb, zc] = sc.graphic.zones, Tp = unit(root, zt, { dir: [-80, 0] }), Bt = unit(root, zb, { delay: .12, dir: [-80, 0] }), Ch = unit(root, zc, { delay: .24, dir: [80, 0] });
    T(Tp.c, 'HARD CAP?', { left: '50px', top: '90px', font: '400 150px/1 var(--cond)', letterSpacing: '.01em' });
    const no = T(Tp.c, 'NO', { left: '50px', top: '84px', font: '400 150px/1 var(--cond)', color: 'var(--red)', clipPath: 'inset(0 100% 0 0)', background: '#FCFCFC', width: '900px', height: '170px' });
    const x = svgIn(Tp.c, Tp.z, '0 0 1000 300', `<g id="x" ${STK} stroke="#FC381C" stroke-width="22"><path d="M780 60 L900 220"/><path d="M900 60 L780 220"/></g>`).querySelector('#x');
    T(Bt.c, '// the rule', { left: '40px', top: '34px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    T(Bt.c, 'Genuine students who meet the requirements <span style="color:var(--red);font-family:var(--serif);font-style:italic;font-weight:400;font-size:1.14em">can still apply</span>', { left: '40px', top: '86px', width: '900px', font: '700 46px/1.2 var(--sans)', letterSpacing: '-.01em' });
    T(Bt.c, 'planning level ≠ cut-off', { left: '40px', top: '258px', font: '500 26px var(--mono)', color: 'var(--grey)' });
    const lock = svgIn(Ch.c, Ch.z, '0 0 620 240', `<g transform="translate(240 140)"><g id="shackle" ${STK} stroke-width="14" fill="none"><path d="M-46 -20 V-62 a46 46 0 0 1 92 0 V-20"/></g><rect x="-76" y="-22" width="152" height="112" rx="20" fill="#E8C48A" ${STK} stroke-width="6"/><circle cx="0" cy="26" r="13" fill="#120E0A"/><rect x="-4" y="30" width="8" height="30" rx="4" fill="#120E0A"/></g><text x="40" y="52" ${MONO} font-size="24" fill="#86847E">// access</text><text id="lt" x="470" y="140" ${SANS} font-weight="700" font-size="40" text-anchor="middle" fill="#100C0C">LOCKED</text>`);
    const shackle = lock.querySelector('#shackle'), lt2 = lock.querySelector('#lt');
    return { units: [Tp, Bt, Ch], update(lt, dur) {
      [Tp, Bt, Ch].forEach((o) => animUnit(o, lt, dur, .5, .3));
      const xk = spring((lt - .5) / .35); x.setAttribute('transform', `translate(840 140) scale(${xk}) translate(-840 -140)`); x.style.opacity = lt < 1.3 ? 1 : 1 - clamp((lt - 1.3) / .15);
      no.style.clipPath = `inset(0 ${100 - 100 * outCubic((lt - 1.3) / .5)}% 0 0)`;
      const o = spring((lt - 1.9) / .4); shackle.setAttribute('transform', `translate(${o * 30} ${-o * 28}) rotate(${o * -26} 46 -20)`); lt2.textContent = lt > 1.95 ? 'OPEN' : 'LOCKED'; lt2.setAttribute('fill', lt > 1.95 ? '#1a8a52' : '#100C0C');
      Bt.u.style.opacity *= 1;
    } };
  }

  // ---- 6 : planning level (diagram + callout + chip) ----
  function scene6(root, sc) {
    const [zd, zc, zp] = sc.graphic.zones, D6 = unit(root, zd, { dir: [-80, 0] }), Co = unit(root, zc, { delay: .15, dir: [0, 80] }), Ch = unit(root, zp, { delay: .3, dir: [80, 0] });
    T(D6.c, '// processing', { left: '36px', top: '30px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const lanes = [['PRIORITY', 130, '#FC381C'], ['STANDARD', 270, '#B6B4B0']];
    const svg = svgIn(D6.c, D6.z, '0 0 720 620', `
      ${lanes.map(([n, y, c]) => `<rect x="40" y="${y}" width="640" height="84" rx="42" fill="#EDEBE6" ${STK} stroke-width="4"/><text x="70" y="${y - 12}" ${MONO} font-size="22" fill="#86847E">${n} LANE</text>`).join('')}
      <g id="dots"></g>
      <text x="40" y="440" ${MONO} font-size="22" fill="#86847E">PROVIDER ALLOCATION</text>
      <rect x="40" y="456" width="640" height="52" rx="26" fill="#EDEBE6" ${STK} stroke-width="4"/><rect id="meter" x="44" y="460" width="0" height="44" rx="22" fill="#1F6F6B"/>
      <text id="mt" x="680" y="548" text-anchor="end" ${MONO} font-size="22" fill="#86847E">filling…</text>`);
    const dots = svg.querySelector('#dots'), meter = svg.querySelector('#meter'), mt = svg.querySelector('#mt');
    const NDOT = 7; const dotEls = [...Array(NDOT * 2)].map((_, i) => { const c = document.createElementNS(NS, 'circle'); c.setAttribute('r', 18); c.setAttribute('fill', i < NDOT ? '#FC381C' : '#86847E'); c.setAttribute('stroke', '#120E0A'); c.setAttribute('stroke-width', 4); dots.appendChild(c); return c; });
    T(Co.c, '2027 PLANNING LEVEL', { left: '34px', top: '34px', font: '500 24px var(--mono)', color: 'var(--grey)', letterSpacing: '.06em' });
    const cnum = T(Co.c, '0', { left: '34px', top: '96px', font: '700 84px/1 var(--sans)', letterSpacing: '-.03em', color: 'var(--red)' });
    T(Co.c, 'provider allocation figure, not a cut-off', { left: '34px', top: '204px', width: '372px', font: '500 21px/1.3 var(--mono)', color: 'var(--grey)' });
    T(Ch.c, 'applying from', { left: '36px', top: '34px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    T(Ch.c, 'OUTSIDE<br>AUSTRALIA', { left: '36px', top: '76px', font: '400 56px/1.05 var(--cond)', letterSpacing: '.01em' });
    return { units: [D6, Co, Ch], update(lt, dur) {
      [D6, Co, Ch].forEach((o) => animUnit(o, lt, dur, .5, .3));
      dotEls.forEach((c, i) => { const pri = i < NDOT, j = pri ? i : i - NDOT, sp = pri ? 330 : 120, y = pri ? 172 : 312, x = 70 + ((j * (580 / NDOT) + Math.max(0, lt - .6) * sp) % 580); const k = clamp((lt - .5 - j * .05) * 5); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('opacity', k); });
      meter.setAttribute('width', 632 * inOut((lt - 1) / 2.2)); mt.textContent = lt > 3.4 ? 'priority only' : 'filling…';
      cnum.textContent = Math.round(295000 * inOut((lt - .6) / 1.5)).toLocaleString('en-US');
    } };
  }

  // ---- 7 : genuine student (two cards) ----
  function scene7(root, sc) {
    const [zl, zr] = sc.graphic.zones, L = unit(root, zl, { dir: [-90, 0] }), R = unit(root, zr, { delay: .15, dir: [0, 90] });
    h('div', 'dots3', null, L.c, '<i></i><i></i><i></i>'); T(L.c, 'GTE · genuine student', { left: '40px', top: '74px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const prompts = ['Why this course?', 'Why this college?', 'How does it help you?'], answers = ['Builds the skills my career needs.', 'Strong industry links and support.', 'Leads to a role back home.'];
    const rows = prompts.map((p, i) => { const r = T(L.c, '', { left: '34px', top: 124 + i * 150 + 'px', width: '510px', height: '130px', background: '#FCFCFC' }, 'row'); T(r, p, { left: '18px', top: '12px', font: '700 28px var(--sans)' }); const a = T(r, '', { left: '18px', top: '58px', width: '470px', font: '500 21px/1.35 var(--mono)', color: '#4a4844' }); return { r, a, txt: answers[i] }; });
    T(R.c, '// check', { left: '40px', top: '30px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const lines = ['course fits plan', 'college fits course', 'clear benefit', 'honest + specific'];
    const ch = lines.map((t, i) => { const r = T(R.c, '', { left: '40px', top: 90 + i * 74 + 'px', width: '500px', height: '56px', background: '#FCFCFC' }, 'row'); T(r, t, { left: '70px', top: '14px', font: '600 26px var(--sans)' }); const b = T(r, '', { left: '14px', top: '11px', width: '34px', height: '34px', borderRadius: '8px', border: '3px solid #120E0A', background: '#fff', font: '700 24px/28px var(--sans)', textAlign: 'center' }); return { r, b }; });
    const mag = svgIn(R.c, R.z, '0 0 580 600', `<g id="mg" transform="translate(400 470)"><circle cx="0" cy="0" r="72" fill="rgba(252,252,252,.55)" ${STK} stroke-width="10"/><path d="M52 52 L110 112" ${STK} stroke-width="20"/></g>`).querySelector('#mg');
    const wc = T(R.c, 'max 150 words', { left: '40px', top: '420px', background: 'var(--red)', color: '#fff', borderRadius: '999px', border: '4px solid #120E0A', font: '700 34px var(--sans)', padding: '14px 28px', transformOrigin: '0 50%' });
    return { units: [L, R], update(lt, dur) {
      animUnit(L, lt, dur, .5, .3); animUnit(R, lt, dur, .5, .3);
      rows.forEach((o, i) => { pop(o.r, lt, .45 + i * .2, 0, -40); const n = Math.floor(o.txt.length * clamp((lt - 1 - i * .7) / .9)); o.a.textContent = o.txt.slice(0, n) + (n < o.txt.length && n > 0 ? '▌' : ''); });
      ch.forEach((o, i) => { pop(o.r, lt, .6 + i * .15, 0, 40); const on = lt > 2.2 + i * .35; o.b.textContent = on ? '✓' : ''; o.b.style.background = on ? 'var(--green)' : '#fff'; });
      const m = clamp((lt - 1.2) / 2.6); mag.setAttribute('transform', `translate(${380 + 60 * Math.sin(m * Math.PI * 2)} ${300 + 180 * m}) scale(${spring((lt - 1) / .4)})`);
      wc.style.transform = `scale(${spring((lt - 3.6) / .4) * press(lt, 3.9)})`; wc.style.opacity = clamp((lt - 3.6) * 6);
    } };
  }

  // ---- 8 : work limit (hero card: calendar + gauge) ----
  function scene8(root, sc) {
    const z = sc.graphic.zones[0], o = unit(root, z, { dir: [-60, 60] });
    T(o.c, '// fortnight', { left: '40px', top: '30px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const days = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
    days.forEach((d, i) => T(o.c, d, { left: 40 + i * 96 + 'px', top: '84px', width: '84px', textAlign: 'center', font: '500 22px var(--mono)', color: 'var(--grey)' }));
    const cells = [...Array(14)].map((_, n) => { const i = n % 7, wk = Math.floor(n / 7), wd = i < 5, c = T(o.c, '', { left: 40 + i * 96 + 'px', top: 120 + wk * 120 + 'px', width: '84px', height: '100px', borderRadius: '14px', border: '3px solid #120E0A', background: wd ? '#FCE0DA' : '#EDEBE6' }); T(c, String(n + 1), { left: '10px', top: '8px', font: '500 20px var(--mono)', color: 'var(--grey)' }); return { c, wd }; });
    T(o.c, '■ in session (work allowed, capped)', { left: '40px', top: '400px', font: '500 24px var(--mono)', color: 'var(--red)' });
    T(o.c, '□ weekends', { left: '40px', top: '440px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const g = svgIn(o.c, z, '0 0 1200 640', `<g transform="translate(960 360)"><path d="M-200 0 A200 200 0 0 1 200 0" fill="none" stroke="#EDEBE6" stroke-width="46" stroke-linecap="round"/><path d="M-200 0 A200 200 0 0 1 200 0" fill="none" stroke="#120E0A" stroke-width="58" stroke-linecap="round" opacity=".08"/><path id="arc" d="M-200 0 A200 200 0 0 1 200 0" fill="none" stroke="#FC381C" stroke-width="40" stroke-linecap="round" pathLength="100" stroke-dasharray="0 100"/>
      <g id="nd"><path d="M0 0 L-150 0" ${STK} stroke-width="10"/><circle r="22" fill="#120E0A"/></g>
      <text id="gv" y="110" text-anchor="middle" ${SANS} font-weight="700" font-size="110" fill="#100C0C">0</text><text y="160" text-anchor="middle" ${MONO} font-size="28" fill="#86847E">HOURS / FORTNIGHT</text></g>
      <rect x="800" y="560" width="320" height="52" rx="26" fill="#FC381C" ${STK} stroke-width="4"/><text x="960" y="595" text-anchor="middle" ${MONO} font-weight="700" font-size="26" fill="#fff">in session only</text>`);
    const arc = g.querySelector('#arc'), nd = g.querySelector('#nd'), gv = g.querySelector('#gv');
    return { units: [o], update(lt, dur) {
      animUnit(o, lt, dur, .55, .3);
      cells.forEach((c, i) => { const k = spring((lt - .5 - i * .035) / .35); c.c.style.opacity = clamp((lt - .5 - i * .035) * 8); c.c.style.transform = `scale(${.6 + .4 * k})`; });
      const p = inOut((lt - 1) / 1.6); arc.setAttribute('stroke-dasharray', `${p * 100} 100`); nd.setAttribute('transform', `rotate(${p * 180})`); gv.textContent = Math.round(48 * p);
    } };
  }

  // ---- 9 : onshore charge (banner + card) ----
  function scene9(root, sc) {
    const [zb, zc] = sc.graphic.zones, B = unit(root, zb, { dir: [90, 0] }), C = unit(root, zc, { delay: .12, dir: [-80, 0] });
    B.c.style.background = '#181818';
    T(B.c, 'ONSHORE APPLICATION CHARGE', { left: '44px', top: '40px', font: '500 26px var(--mono)', color: '#B6B4B0', letterSpacing: '.06em' });
    T(B.c, 'from <span style="color:var(--red);font-family:var(--serif);font-style:italic;font-weight:400;font-size:1.1em">28 Nov 2026</span>', { left: '44px', top: '92px', font: '700 78px/1 var(--sans)', color: '#FCFCFC', letterSpacing: '-.02em' });
    T(B.c, 'per person · amount on the Home Affairs site', { left: '44px', top: '188px', font: '500 24px var(--mono)', color: '#86847E' });
    T(C.c, '// inside australia', { left: '40px', top: '30px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const map = svgIn(C.c, C.z, '0 0 860 620', `<g transform="translate(300 360)"><polygon points="-250,0 0,130 0,160 -250,30" fill="#CFCBC3" ${STK}/><polygon points="0,130 250,0 250,30 0,160" fill="#B9B5AC" ${STK}/><polygon points="0,-130 250,0 0,130 -250,0" fill="#EFEDE8" ${STK}/><g transform="scale(1 .5) rotate(45)"><path d="M-120 -30 L-95 -62 L-45 -70 L-20 -100 L10 -78 L32 -94 L55 -46 L88 -30 L118 14 L102 70 L70 86 L32 78 L0 100 L-48 86 L-80 54 L-118 40 Z" fill="#E8C48A" ${STK} stroke-width="6"/></g></g>
      <g id="pin" transform="translate(300 330)"><polygon points="-30,-44 30,-44 0,0" fill="#FC381C" ${STK} stroke-width="4"/><circle cy="-64" r="40" fill="#FC381C" ${STK} stroke-width="4"/><circle cy="-64" r="14" fill="#FCFCFC"/></g>
      <g id="visa" transform="translate(600 300) rotate(-8)"><rect x="-110" y="-70" width="220" height="140" rx="18" fill="#1F6F6B" ${STK} stroke-width="6"/><rect x="-110" y="-34" width="220" height="26" fill="#175653"/><text x="-90" y="42" ${MONO} font-size="24" font-weight="700" fill="#FCFCFC">VISA</text></g>
      <g id="rings" fill="none" stroke="#FC381C" stroke-width="5"><ellipse id="rg0" cx="300" cy="360"/><ellipse id="rg1" cx="300" cy="360"/><ellipse id="rg2" cx="300" cy="360"/></g>
      <g id="plus">${[0, 1, 2, 3, 4].map((i) => `<g id="cn${i}" ${STK} stroke-width="5"><path d="M-60 0 v16 a60 24 0 0 0 120 0 v-16 z" fill="#E8C48A"/><ellipse rx="60" ry="24" fill="#F6DDAA"/></g>`).join('')}</g>
      <text id="pl" x="600" y="430" text-anchor="middle" ${SANS} font-weight="700" font-size="76" fill="#FC381C">+</text>`);
    const pin = map.querySelector('#pin'), pl = map.querySelector('#pl'), visa = map.querySelector('#visa'), rg = [0, 1, 2].map((i) => map.querySelector('#rg' + i)), cn = [0, 1, 2, 3, 4].map((i) => map.querySelector('#cn' + i));
    const nw = T(B.c, 'NEW', { right: '44px', top: '36px', background: 'var(--red)', color: '#fff', font: '700 26px var(--mono)', padding: '8px 18px', borderRadius: '999px', border: '3px solid #FCFCFC' });
    const sweep = T(B.c, '', { left: '44px', top: '168px', height: '5px', width: '0px', background: 'var(--red)', borderRadius: '3px' });
    return { units: [B, C], update(lt, dur) {
      animUnit(B, lt, dur, .5, .3); animUnit(C, lt, dur, .5, .3);
      const k = spring((lt - .5) / .5); pin.setAttribute('transform', `translate(300 ${330 - Math.abs(Math.sin(lt * 2.6)) * 12}) scale(${.4 + .6 * k})`); pin.style.opacity = clamp((lt - .5) * 5);
      visa.setAttribute('transform', `translate(600 ${300 + Math.sin(lt * 2) * 5}) rotate(-8)`); visa.style.opacity = clamp((lt - .8) * 5);
      cn.forEach((c, i) => { const t0 = 1.6 + i * .55, k2 = spring((lt - t0) / .4); c.setAttribute('transform', `translate(600 ${520 - i * 17 - (1 - k2) * 150})`); c.style.opacity = clamp((lt - t0) * 8); });
      rg.forEach((e, i) => { const p = lt < .6 ? 0 : ((lt * .8 + i / 3) % 1); e.setAttribute('rx', 16 + 170 * p); e.setAttribute('ry', 8 + 85 * p); e.setAttribute('opacity', .55 * (1 - p)); });
      pl.style.opacity = clamp((lt - 2.1) * 6); pl.setAttribute('transform', `translate(0 ${-10 * (1 - spring((lt - 2.1) / .4)) + Math.sin(lt * 5) * 5})`);
      nw.style.opacity = lt < .8 ? 0 : .55 + .45 * Math.abs(Math.sin(lt * 3)); nw.style.transform = `scale(${1 + .06 * Math.sin(lt * 6)})`; sweep.style.width = 700 * inOut(((lt * .5) % 1) * 1.1) + 'px'; sweep.style.opacity = lt < .8 ? 0 : 1;
    } };
  }

  // ---- 10 : add it up (triptych + total bar) ----
  function scene10(root, sc) {
    const us = sc.graphic.zones.map((z, i) => unit(root, z, { delay: i * .14, dir: [0, 80] })), [a, b, c] = us, zs = sc.graphic.zones;
    const card = (o, title, sub, svgInner) => { T(o.c, title, { left: '0', right: '0', top: '372px', textAlign: 'center', font: '700 44px var(--sans)' }); T(o.c, sub, { left: '0', right: '0', top: '436px', textAlign: 'center', font: '500 24px var(--mono)', color: 'var(--grey)' }); svgIn(o.c, o.z, '0 0 380 520', svgInner); };
    card(a, 'tuition + living', 'course fees · AUD 29,710', `<g transform="translate(190 190)"><rect x="-120" y="-100" width="240" height="190" rx="14" fill="#EFEDE8" ${STK} stroke-width="6"/><path d="M-150 -100 L0 -170 L150 -100 Z" fill="#1F6F6B" ${STK} stroke-width="6"/><g fill="#B6B4B0" ${STK} stroke-width="4"><rect x="-90" y="-70" width="34" height="120"/><rect x="-17" y="-70" width="34" height="120"/><rect x="56" y="-70" width="34" height="120"/></g></g>`);
    card(b, 'flights', 'there and back', `<g transform="translate(190 200) rotate(-24)"><path d="M-130 0 L120 -18 C150 -18 150 18 120 18 L-130 0 Z" fill="#FCFCFC" ${STK} stroke-width="6"/><path d="M-20 -4 L-70 -90 L-40 -92 L30 -10 Z M-20 4 L-70 90 L-40 92 L30 10 Z" fill="#E8C48A" ${STK} stroke-width="6"/><path d="M-120 0 L-150 -40 L-125 -40 L-95 -4 Z" fill="#FC381C" ${STK} stroke-width="5"/></g>`);
    card(c, 'health cover', 'OSHC · whole stay', `<g transform="translate(190 200)"><path d="M0 -130 L100 -92 V8 C100 74 50 112 0 134 C-50 112 -100 74 -100 8 V-92 Z" fill="#1F6F6B" ${STK} stroke-width="6"/><rect x="-12" y="-52" width="24" height="88" rx="5" fill="#FCFCFC" ${STK} stroke-width="4"/><rect x="-44" y="-20" width="88" height="24" rx="5" fill="#FCFCFC" ${STK} stroke-width="4"/></g>`);
    const gaps = [zs[0].x + zs[0].w + 17, zs[1].x + zs[1].w + 17].map((x) => T(root, '+', { left: x - 24 + 'px', top: '640px', width: '48px', textAlign: 'center', font: '700 64px/1 var(--sans)', color: 'var(--red)' }));
    const tb = unit(root, { x: 96, y: 960, w: 1208, h: 64 }, { delay: .5, dir: [0, 40] });
    tb.c.style.borderRadius = '999px'; tb.c.style.overflow = 'hidden'; tb.u.firstChild.style.borderRadius = '999px';
    const segs = [['#1F6F6B', .45], ['#E8C48A', .2], ['#FC381C', .35]].map(([col, w]) => T(tb.c, '', { top: 0, bottom: 0, background: col, width: 0, borderRight: '4px solid #120E0A' }));
    const q = T(tb.c, '= ?', { left: '0', right: '0', top: '10px', textAlign: 'center', font: '700 34px var(--mono)' });
    return { units: [...us, tb], update(lt, dur) {
      [...us, tb].forEach((o) => animUnit(o, lt, dur, .5, .3));
      gaps.forEach((g, i) => { const k = spring((lt - .8 - i * .2) / .4); g.style.opacity = clamp((lt - .8 - i * .2) * 6) * (1 - clamp((lt - (dur - .3)) / .3)); g.style.transform = `scale(${k})`; });
      const p = inOut((lt - 1.8) / 1.2); let x = 0;
      segs.forEach((s, i) => { const w = [.45, .2, .35][i] * 1200 * p; s.style.left = x + 'px'; s.style.width = w + 'px'; x += w; });
      q.textContent = p > .98 ? 'TOTAL' : '= ?'; q.style.color = p > .5 ? '#fff' : '#100C0C'; q.style.textShadow = p > .5 ? '0 0 6px #120E0A' : 'none';
    } };
  }

  // ---- 11 : CoE (stack + chip) ----
  function scene11(root, sc) {
    const [zt, zb, zc] = sc.graphic.zones, Tp = unit(root, zt, { dir: [-80, 0] }), Bt = unit(root, zb, { delay: .1, dir: [-80, 0] }), Ch = unit(root, zc, { delay: .2, dir: [80, 0] });
    T(Tp.c, 'CONFIRMATION OF ENROLMENT', { left: '40px', top: '34px', font: '500 24px var(--mono)', color: 'var(--grey)', letterSpacing: '.06em' });
    T(Tp.c, 'CoE', { left: '40px', top: '84px', font: '400 140px/1 var(--cond)' });
    [0, 1, 2].forEach((i) => T(Tp.c, '', { left: '320px', top: 100 + i * 52 + 'px', width: [400, 330, 360][i] + 'px', height: '16px', borderRadius: '8px', background: '#E4E2DD', border: '3px solid #120E0A' }));
    const st = T(Tp.c, 'VALID', { left: '748px', top: '104px', font: '700 54px var(--sans)', color: '#1a8a52', border: '8px solid #1a8a52', borderRadius: '14px', padding: '6px 22px', background: 'rgba(54,216,129,.12)', transformOrigin: '50% 50%' });
    T(Bt.c, '// check it matches', { left: '40px', top: '34px', font: '500 24px var(--mono)', color: 'var(--grey)' });
    const items = ['course', 'college', 'dates'].map((t, i) => { const r = T(Bt.c, '', { left: 40 + i * 300 + 'px', top: '100px', width: '280px', height: '84px', background: '#FCFCFC' }, 'row'); const b = T(r, '', { left: '14px', top: '22px', width: '38px', height: '38px', borderRadius: '9px', border: '3px solid #120E0A', background: '#fff', font: '700 28px/32px var(--sans)', textAlign: 'center' }); T(r, t, { left: '68px', top: '24px', font: '700 32px var(--sans)' }); return { r, b }; });
    T(Bt.c, 'course · college · dates', { left: '40px', top: '236px', font: '500 26px var(--mono)', color: 'var(--grey)' });
    const badge = svgIn(Ch.c, Ch.z, '0 0 620 240', `<g transform="translate(130 120)"><circle r="76" fill="#36D881" ${STK} stroke-width="7"/><path id="ck" d="M-40 4 L-10 36 L44 -30" fill="none" ${STK} stroke-width="16" stroke-dasharray="130" stroke-dashoffset="130"/></g>`).querySelector('#ck');
    T(Ch.c, 'valid<br>CoE', { left: '250px', top: '56px', font: '400 84px/1 var(--cond)' });
    return { units: [Tp, Bt, Ch], update(lt, dur) {
      [Tp, Bt, Ch].forEach((o) => animUnit(o, lt, dur, .4, .25));
      const k = spring((lt - .6) / .35); st.style.opacity = clamp((lt - .6) * 8); st.style.transform = `rotate(-9deg) scale(${1.7 - .7 * k})`;
      items.forEach((o, i) => { const on = lt > .9 + i * .25; o.b.textContent = on ? '✓' : ''; o.b.style.background = on ? 'var(--green)' : '#fff'; });
      badge.setAttribute('stroke-dashoffset', 130 * (1 - clamp((lt - 1.3) / .35)));
    } };
  }

  // ---- 12 : end card ----
  function scene12(root, sc) {
    const [zc, zv] = sc.graphic.zones, C = unit(root, zc, { dir: [0, 80] });
    T(C.c, '// your checklist', { left: '48px', top: '36px', font: '500 26px var(--mono)', color: 'var(--grey)' });
    T(C.c, 'Comment', { left: '48px', top: '90px', font: '700 100px/1 var(--sans)', letterSpacing: '-.03em' });
    const word = T(C.c, 'AUSTRALIA', { left: '48px', top: '210px', font: '400 200px/1 var(--cond)', color: 'transparent', letterSpacing: '.01em', transformOrigin: '0 50%', backgroundImage: 'linear-gradient(100deg,#FC381C 0%,#FC381C 42%,#FF9A86 50%,#FC381C 58%,#FC381C 100%)', backgroundSize: '300% 100%', webkitBackgroundClip: 'text', backgroundClip: 'text' });
    const bub = svgIn(C.c, C.z, '0 0 1080 560', `<g id="bb" transform="translate(930 100)"><path d="M-110 -70 h220 a24 24 0 0 1 24 24 v92 a24 24 0 0 1 -24 24 h-110 l-50 44 v-44 h-60 a24 24 0 0 1 -24 -24 v-92 a24 24 0 0 1 24 -24 z" fill="#FCFCFC" ${STK} stroke-width="6"/><circle class="dd" cx="-50" cy="0" r="9" fill="#120E0A"/><circle class="dd" cx="0" cy="0" r="9" fill="#120E0A"/><circle class="dd" cx="50" cy="0" r="9" fill="#120E0A"/></g>`).querySelector('#bb');
    const dd = [...bub.querySelectorAll('.dd')];
    const me = T(C.c, '', { left: '48px', top: '460px', width: '700px', height: '64px' });
    T(me, 'V', { left: '0', top: '0', width: '56px', height: '56px', borderRadius: '50%', background: 'var(--red)', border: '4px solid #120E0A', color: '#fff', font: '700 34px/50px var(--sans)', textAlign: 'center' });
    T(me, 'Vinoth', { left: '76px', top: '2px', font: '700 44px var(--sans)' });
    const ver = T(root, 'verify on <b style="color:var(--ink)">immi.homeaffairs.gov.au</b>', { left: zv.x + 'px', top: zv.y + 'px', width: zv.w + 'px', font: '500 28px var(--mono)', color: 'var(--grey)' });
    return { units: [C], update(lt, dur) {
      animUnit(C, lt, dur, .55, 0.01);
      const k = spring((lt - .5) / .5); word.style.transform = `scale(${(.85 + .15 * k) * (1 + (lt > 1.5 ? .015 * Math.sin(lt * 4) : 0))})`; word.style.opacity = clamp((lt - .5) * 5); word.style.backgroundPosition = (150 - ((lt * .55) % 1) * 150 * 2) + '% 0';
      dd.forEach((d, i) => d.setAttribute('cy', -12 * Math.max(0, Math.sin(lt * 7 - i * .9))));
      const bk = spring((lt - .9) / .5); bub.setAttribute('transform', `translate(930 ${100 + Math.sin(lt * 2.4) * 6}) rotate(${6 + Math.sin(lt * 1.8) * 3}) scale(${bk * .85})`);
      pop(me, lt, 1.3, 20); pop(ver, lt, 1.8, 14);
    } };
  }

  window.SCENES_3_12 = { 3: scene3, 4: scene4, 5: scene5, 6: scene6, 7: scene7, 8: scene8, 9: scene9, 10: scene10, 11: scene11, 12: scene12 };
})();
