import json, os, re, glob, math, random, subprocess, wave, array
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, SR = 1080, 1920, 30, 44100
here = os.path.dirname(os.path.abspath(__file__))
VROOT = os.path.abspath(os.path.join(here, '..', '..'))
text = open(os.path.join(here, 'vo19.txt')).read().strip()
al = json.load(open(os.path.join(here, 'align19.json')))
cs, ce = al['character_start_times_seconds'], al['character_end_times_seconds']
VO_END = ce[-1]; T = VO_END + 2.8
words = [(m.group(), cs[m.start()], ce[m.end() - 1]) for m in re.finditer(r'\S+', text)]
sents, cur = [], []
for w in words:
    cur.append(w)
    if w[0][-1] in '.?!':
        sents.append(cur); cur = []
if cur: sents.append(cur)
starts = [s[0][1] for s in sents]
def fp(bold=True, size=60):
    c = glob.glob('/usr/share/fonts/**/DejaVuSans%s.ttf' % ('-Bold' if bold else ''), recursive=True)
    return ImageFont.truetype(c[0], size) if c else ImageFont.load_default(size=size)
F_HEAD = fp(True, 66); F_BODY = fp(True, 66); F_TAG = fp(True, 40); F_SMALL = fp(False, 38)
F_CTA = fp(True, 150); F_CTA2 = fp(True, 56); F_LBL = fp(True, 40)
NAVY, TEAL, YEL, WHITE, MUTED, CARD = (10, 26, 58), (8, 58, 74), (255, 210, 63), (255, 255, 255), (120, 140, 178), (18, 43, 92)
BLUE, RED, GREEN, PAPER = (90, 170, 255), (255, 90, 90), (80, 220, 140), (236, 242, 252)
def clamp(x): return max(0.0, min(1.0, x))
def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2
def ease(x):
    x = clamp(x); return 1 - (1 - x) ** 3
base = Image.new('RGB', (W, H), NAVY); bd = ImageDraw.Draw(base)
for y in range(H):
    k = y / H
    bd.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (TEAL[i] - NAVY[i]) * k) for i in range(3)))
_lg = Image.open(os.path.join(VROOT, 'Logo', 'vvisa-logo-v2.png')).convert('RGBA')
logo = Image.new('RGB', _lg.size, WHITE); logo.paste(_lg, mask=_lg.split()[3])
lw = 400; logo = logo.resize((lw, int(logo.height * lw / logo.width)))
base.paste(Image.new('RGB', (lw + 40, logo.height + 40), WHITE), (60, 60)); base.paste(logo, (80, 80))
def wrap(d, items, font, maxw):
    lines, line = [], []
    for it in items:
        trial = ' '.join([x[0] for x in line] + [it[0]])
        if line and d.textlength(trial, font=font) > maxw:
            lines.append(line); line = []
        line.append(it)
    if line: lines.append(line)
    return lines
def ctext(d, y, s, font, fill):
    d.text(((W - d.textlength(s, font=font)) / 2, y), s, font=font, fill=fill)
def plane(d, x, y, sz, ang=0.0, fill=YEL):
    pts = [(1, 0), (-0.6, -0.9), (-0.3, 0), (-0.6, 0.9)]
    c, s = math.cos(ang), math.sin(ang)
    P = [(x + sz * (px * c - py * s), y + sz * (px * s + py * c)) for px, py in pts]
    d.polygon(P, fill=fill)
# ---- icon scenes: (d, cx, cy, sc, lt, t) ----
def sc_cap(d, cx, cy, sc, lt, t):
    d.polygon([(cx, cy - 70 * sc), (cx + 150 * sc, cy - 12 * sc), (cx, cy + 46 * sc), (cx - 150 * sc, cy - 12 * sc)], fill=YEL)
    d.rounded_rectangle([cx - 90 * sc, cy + 14 * sc, cx + 90 * sc, cy + 110 * sc], radius=int(30 * sc) + 1, fill=(230, 180, 40))
    sw = math.sin(t * 3) * 14 * sc
    d.line([(cx + 110 * sc, cy - 6 * sc), (cx + 110 * sc + sw, cy + 100 * sc)], fill=YEL, width=max(2, int(8 * sc)))
    d.ellipse([cx + 110 * sc + sw - 12 * sc, cy + 96 * sc, cx + 110 * sc + sw + 12 * sc, cy + 120 * sc], fill=YEL)
def sc_cal(d, cx, cy, sc, lt, t):
    x0, y0, w, h = cx - 220 * sc, cy - 170 * sc, 440 * sc, 340 * sc
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=int(34 * sc) + 1, fill=PAPER)
    d.rounded_rectangle([x0, y0, x0 + w, y0 + 70 * sc], radius=int(34 * sc) + 1, fill=RED)
    for i in range(4):
        gx = x0 + 30 * sc + i * 100 * sc; on = (i in (1, 2)) and lt > 0.35 + 0.3 * (i - 1)
        d.rounded_rectangle([gx, y0 + 110 * sc, gx + 80 * sc, y0 + 190 * sc], radius=int(14 * sc) + 1, fill=YEL if on else (200, 210, 230))
        d.text((gx + 22 * sc, y0 + 128 * sc), 'M%d' % (i + 1), font=F_LBL, fill=NAVY)
    d.text((x0 + 30 * sc, y0 + 230 * sc), '3-4 MONTHS', font=F_LBL, fill=NAVY)
def sc_clock(d, cx, cy, sc, lt, t):
    r = 170 * sc
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAPER, outline=YEL, width=max(3, int(10 * sc)))
    for k in range(12):
        a = k * math.pi / 6; d.line([(cx + 0.82 * r * math.sin(a), cy - 0.82 * r * math.cos(a)), (cx + 0.94 * r * math.sin(a), cy - 0.94 * r * math.cos(a))], fill=NAVY, width=4)
    a1 = lt * 2 * math.pi * 0.35 + 0.5
    d.line([(cx, cy), (cx + 0.5 * r * math.sin(a1), cy - 0.5 * r * math.cos(a1))], fill=NAVY, width=12)
    d.line([(cx, cy), (cx + 0.8 * r * math.sin(a1 * 12), cy - 0.8 * r * math.cos(a1 * 12))], fill=RED, width=5)
    ctext(d, cy + r + 40 * sc, 'EARLY', F_LBL, YEL)
def sc_uni(d, cx, cy, sc, lt, t):
    d.polygon([(cx - 220 * sc, cy - 40 * sc), (cx, cy - 170 * sc), (cx + 220 * sc, cy - 40 * sc)], fill=YEL)
    d.rectangle([cx - 200 * sc, cy - 40 * sc, cx + 200 * sc, cy - 20 * sc], fill=PAPER)
    for k in range(5):
        x = cx - 170 * sc + k * 85 * sc
        d.rectangle([x, cy - 10 * sc, x + 36 * sc, cy + 130 * sc], fill=PAPER)
    d.rectangle([cx - 230 * sc, cy + 130 * sc, cx + 230 * sc, cy + 160 * sc], fill=PAPER)
    fx = cx + 260 * sc; d.line([(fx, cy + 160 * sc), (fx, cy - 150 * sc)], fill=WHITE, width=6)
    wv = math.sin(t * 6) * 14 * sc
    d.polygon([(fx, cy - 150 * sc), (fx + 90 * sc, cy - 128 * sc + wv), (fx, cy - 100 * sc)], fill=RED)
def sc_case(d, cx, cy, sc, lt, t):
    jig = math.sin(lt * 9) * 6 * sc * (1 - clamp(lt))
    x0 = cx - 150 * sc + jig
    d.arc([x0 + 80 * sc, cy - 150 * sc, x0 + 220 * sc, cy - 30 * sc], 180, 360, fill=PAPER, width=int(14 * sc) + 1)
    d.rounded_rectangle([x0, cy - 60 * sc, x0 + 300 * sc, cy + 110 * sc], radius=int(24 * sc) + 1, fill=YEL)
    d.line([(x0, cy + 10 * sc), (x0 + 300 * sc, cy + 10 * sc)], fill=NAVY, width=6)
    for k, ox in enumerate([-220, 340]):
        ex = cx + ox * sc * 0.9
        d.ellipse([ex - 50 * sc, cy - 50 * sc, ex + 50 * sc, cy + 50 * sc], outline=BLUE, width=int(10 * sc) + 1)
    d.line([(cx - 170 * sc, cy), (cx + 290 * sc, cy)], fill=BLUE, width=6)
def sc_resume(d, cx, cy, sc, lt, t):
    def card(x, label, col):
        d.rounded_rectangle([x - 150 * sc, cy - 190 * sc, x + 150 * sc, cy + 190 * sc], radius=int(18 * sc) + 1, fill=PAPER)
        for k in range(6):
            d.rectangle([x - 110 * sc, cy - 130 * sc + k * 48 * sc, x + (110 - 30 * (k % 3)) * sc, cy - 110 * sc + k * 48 * sc], fill=(170, 185, 210))
        ctext_small = label
        d.text((x - d.textlength(ctext_small, font=F_LBL) / 2, cy + 180 * sc - 10), ctext_small, font=F_LBL, fill=col)
    card(cx - 190 * sc, 'INDIA', RED)
    d.line([(cx - 290 * sc, cy - 150 * sc), (cx - 90 * sc, cy + 150 * sc)], fill=RED, width=12)
    fl = max(0.05, min(1, lt / 0.5))
    x2 = cx + 190 * sc
    d.rounded_rectangle([x2 - 150 * sc * fl, cy - 190 * sc, x2 + 150 * sc * fl, cy + 190 * sc], radius=int(18 * sc) + 1, fill=PAPER)
    if fl > 0.9:
        d.line([(x2 - 60 * sc, cy + 10 * sc), (x2 - 10 * sc, cy + 60 * sc), (x2 + 70 * sc, cy - 40 * sc)], fill=GREEN, width=14)
        ctext_s = 'COUNTRY'
        d.text((x2 - d.textlength(ctext_s, font=F_LBL) / 2, cy + 170 * sc), ctext_s, font=F_LBL, fill=GREEN)
def sc_net(d, cx, cy, sc, lt, t):
    d.ellipse([cx - 90 * sc, cy - 90 * sc, cx + 90 * sc, cy + 90 * sc], fill=YEL)
    ctext_s = 'ALUMNI'
    d.text((cx - d.textlength(ctext_s, font=F_SMALL) / 2, cy - 16 * sc), ctext_s, font=F_SMALL, fill=NAVY)
    for k in range(4):
        a = -math.pi / 2 + k * math.pi / 2 + math.pi / 4
        px, py = cx + 260 * sc * math.cos(a), cy + 150 * sc * math.sin(a)
        p = back((lt - 0.2 - 0.25 * k) / 0.3)
        if p > 0:
            d.line([(cx, cy), (cx + (px - cx) * p, cy + (py - cy) * p)], fill=BLUE, width=6)
            r = 40 * sc * p
            d.ellipse([px - r, py - r, px + r, py + r], fill=PAPER)
            d.ellipse([px - r * 0.45, py - r * 0.45 - 4, px + r * 0.45, py + r * 0.45 - 4], fill=BLUE)
def sc_timeline(d, cx, cy, sc, lt, t):
    p = ease((lt - 0.1) / 0.5)
    d.text((120, cy - 170), 'VISA TIMELINE', font=F_LBL, fill=WHITE)
    d.rounded_rectangle([120, cy - 120, 960, cy - 70], radius=24, fill=(40, 62, 100))
    d.rounded_rectangle([120, cy - 120, 120 + 620 * p, cy - 70], radius=24, fill=YEL)
    d.text((120, cy + 20), 'JOB OFFER', font=F_LBL, fill=WHITE)
    d.rounded_rectangle([120 + 300 * (1 - p), cy + 70, 120 + 300 * (1 - p) + 560 * p, cy + 120], radius=24, fill=BLUE)
    if p > 0.98:
        d.line([(120 + 300, cy - 150), (120 + 300, cy + 150)], fill=GREEN, width=6)
        d.text((120 + 320, cy + 150), 'OVERLAP = PLAN', font=F_LBL, fill=GREEN)
def sc_bars(d, cx, cy, sc, lt, t):
    hs = [0.45, 0.7, 1.0]
    for k, hh in enumerate(hs):
        p = ease((lt - 0.15 * k) / 0.4)
        x = cx - 260 + k * 200
        d.rounded_rectangle([x, cy + 160 - 320 * hh * p, x + 130, cy + 160], radius=18, fill=YEL if k == 2 else BLUE)
        d.text((x + 40, cy + 180), 'Q%d' % (k + 1), font=F_LBL, fill=WHITE)
    if lt > 0.9:
        ctext(d, cy - 200, 'FASTER', F_LBL, GREEN)
def sc_cta(d, cx, cy, sc, lt, t):
    p = back(lt / 0.45)
    w, h = 520 * p, 230 * p
    d.rounded_rectangle([cx - w / 2, cy - h / 2 - 60, cx + w / 2, cy + h / 2 - 60], radius=int(60 * p) + 1, fill=WHITE)
    if p > 0.5:
        ctext(d, cy - 130, 'DM START', F_BODY, NAVY)
    d.polygon([(cx - 40, cy + h / 2 - 60), (cx - 80, cy + h / 2 + 10), (cx + 10, cy + h / 2 - 60)], fill=WHITE)
    px = -200 + 1300 * clamp((lt - 0.4) / 1.6)
    plane(d, px, cy + 120, 60, -0.15, YEL)
SCENES = [sc_cap, sc_clock, sc_cal, sc_clock, sc_uni, sc_case, sc_resume, sc_resume, sc_net, sc_timeline, sc_bars, sc_cta]
assert len(SCENES) == len(starts), (len(SCENES), len(starts))
# ---- sound events ----
events = []
for i in range(1, len(starts)):
    events.append((starts[i] - 0.1, 'whoosh'))
events += [(starts[1] + 0.3, 'tick'), (starts[2] + 0.5, 'tick'), (starts[2] + 0.8, 'tick'), (starts[3] + 0.3, 'tick'),
           (starts[5] + 0.5, 'pop'), (starts[6] + 0.5, 'pop'), (starts[8] + 0.2, 'pop'), (starts[8] + 0.45, 'pop'), (starts[8] + 0.7, 'pop'), (starts[8] + 0.95, 'pop'),
           (starts[9] + 0.4, 'pop'), (starts[10] + 0.2, 'tick'), (starts[10] + 0.4, 'tick'), (starts[10] + 0.6, 'tick'),
           (VO_END + 0.4, 'ding'), (VO_END + 0.5, 'pop'), (0.3, 'pop')]
def frame(t):
    img = base.copy(); d = ImageDraw.Draw(img)
    for k in range(14):
        x = (k * 137 + t * 22) % W; y = (k * 311 + math.sin(t + k) * 40) % H
        d.ellipse([x, y, x + 5, y + 5], fill=(40, 70, 120))
    d.text((60, 530), 'JOB HUNTING ABROAD', font=F_HEAD, fill=YEL)
    d.text((60, 620), 'after graduation', font=F_SMALL, fill=WHITE)
    ended = t >= VO_END + 0.4
    idx = max([i for i, st in enumerate(starts) if st - 0.15 <= t] or [0])
    if ended:
        idx = len(SCENES) - 1
    lt = t - starts[idx]
    sc = back(lt / 0.45) if lt < 0.45 else 1.0
    if ended: lt = t - (VO_END + 0.4); sc = 1.0
    SCENES[idx](d, 540, 850, sc, max(0.0, lt), t)
    if not ended:
        ctop = 1080
        lines = wrap(d, sents[idx], F_BODY, W - 300)
        ch = len(lines) * 84 + 100
        slide = (1 - ease((t - (starts[idx] - 0.15)) / 0.25)) * 50
        top = ctop + int(slide)
        d.rounded_rectangle([60, top, W - 60, top + ch], radius=48, fill=CARD)
        y = top + 50
        for ln in lines:
            total = sum(d.textlength(w[0], font=F_BODY) for w in ln) + d.textlength(' ', font=F_BODY) * (len(ln) - 1)
            x = (W - total) / 2
            for w in ln:
                d.text((x, y), w[0], font=F_BODY, fill=YEL if t >= w[1] else MUTED)
                x += d.textlength(w[0] + ' ', font=F_BODY)
            y += 84
    else:
        d.rounded_rectangle([60, 1080, W - 60, 1560], radius=48, fill=CARD)
        ctext(d, 1130, 'to V-Visa, and we', F_CTA2, WHITE)
        ctext(d, 1220, 'will plan your job search', F_CTA2, WHITE)
        ctext(d, 1400, 'vvisa.in', F_CTA2, YEL)
    for s0 in starts[1:]:
        a = t - (s0 - 0.1)
        if 0 <= a < 0.12:
            d.rectangle([0, 0, W * a / 0.12, H], fill=YEL)
        elif 0.12 <= a < 0.24:
            d.rectangle([W * (a - 0.12) / 0.12, 0, W, H], fill=YEL)
    prog = min(1, t / T)
    d.rounded_rectangle([60, 1830, W - 60, 1850], radius=10, fill=(40, 62, 100))
    d.rounded_rectangle([60, 1830, 60 + int((W - 120) * prog), 1850], radius=10, fill=YEL)
    return img
# ---- sfx synthesis (pure python) ----
random.seed(7)
def whoosh(dur=0.35):
    n = int(dur * SR); y = 0.0; out = []
    for i in range(n):
        u = i / n; a = 0.02 + 0.25 * u; y += a * (random.uniform(-1, 1) - y)
        out.append(y * math.sin(math.pi * u) * 2.2)
    return out
def pop(dur=0.14):
    n = int(dur * SR); ph = 0.0; out = []
    for i in range(n):
        u = i / n; f = 700 - 480 * u; ph += 2 * math.pi * f / SR
        out.append(math.sin(ph) * math.exp(-u * 14) * 0.9)
    return out
def tick(dur=0.03):
    n = int(dur * SR); return [random.uniform(-1, 1) * math.exp(-i / n * 6) * 0.6 for i in range(n)]
def ding(dur=1.0):
    n = int(dur * SR); out = []
    for i in range(n):
        s = i / SR
        out.append(math.sin(2 * math.pi * 1318 * s) * math.exp(-3 * s) * 0.5 + math.sin(2 * math.pi * 1975 * s) * math.exp(-5 * s) * 0.25)
    return out
SHAPES = {'whoosh': whoosh(), 'pop': pop(), 'tick': tick(), 'ding': ding()}
N = int(T * SR)
buf = array.array('d', [0.0]) * N
for tm, kind in events:
    s0 = int(tm * SR)
    for j, v in enumerate(SHAPES[kind]):
        if s0 + j < N: buf[s0 + j] += v * (0.55 if kind == 'tick' else 1.0)
sfx_wav = os.path.join(here, 'sfx19.wav')
with wave.open(sfx_wav, 'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(b''.join(int(max(-1, min(1, v)) * 0.8 * 32767).to_bytes(2, 'little', signed=True) for v in buf))
print('sfx written, events:', len(events))
silent = os.path.join(here, 'silent2_19.mp4')
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'veryfast', silent], stdin=subprocess.PIPE)
for f in range(int(round(T * FPS))):
    ff.stdin.write(frame(f / FPS).tobytes())
ff.stdin.close(); ff.wait()
print('frames done T=', round(T, 2))
out = os.path.join(VROOT, 'Existing_Video', 'study-visa-work-abroad-jobhunt.mp4')
fc = ("[3:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,highpass=f=80,equalizer=f=3500:t=o:w=1.5:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,apad,aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,asplit=2[vo][vsc];"
      "[1:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.42[m];[m][vsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400[md];"
      "[2:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.9[fx];"
      "[vo][md][fx]amix=inputs=3:duration=first,volume=3,atrim=0:%.2f,loudnorm=I=-14:TP=-1.5:LRA=11[a]" % T)
mixp = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', os.path.join(VROOT, '_work', 'music.flac'),
                       '-i', sfx_wav, '-i', os.path.join(here, 'vo19.mp3'), '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                       '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', '%.2f' % T, out], capture_output=True, text=True)
print('mix rc', mixp.returncode, mixp.stderr[-300:])
print('done')
