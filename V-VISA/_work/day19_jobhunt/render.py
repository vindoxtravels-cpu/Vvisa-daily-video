import json, os, re, glob, subprocess
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
here = os.path.dirname(os.path.abspath(__file__))
VROOT = os.path.abspath(os.path.join(here, '..', '..'))
text = open(os.path.join(here, 'vo19.txt')).read().strip()
al = json.load(open(os.path.join(here, 'align19.json')))
cs, ce = al['character_start_times_seconds'], al['character_end_times_seconds']
VO_END = ce[-1]
T = VO_END + 2.8
words = []
for m in re.finditer(r'\S+', text):
    words.append((m.group(), cs[m.start()], ce[m.end() - 1]))
sents, cur = [], []
for w in words:
    cur.append(w)
    if w[0][-1] in '.?!':
        sents.append(cur); cur = []
if cur: sents.append(cur)
sent_start = [s[0][1] for s in sents]
def fp(bold=True, size=60):
    cands = glob.glob('/usr/share/fonts/**/DejaVuSans%s.ttf' % ('-Bold' if bold else ''), recursive=True) + \
            glob.glob('/usr/share/fonts/**/Liberation*Sans-%s.ttf' % ('Bold' if bold else 'Regular'), recursive=True)
    return ImageFont.truetype(cands[0], size) if cands else ImageFont.load_default(size=size)
F_HEAD = fp(True, 66); F_BODY = fp(True, 80); F_TAG = fp(True, 40); F_SMALL = fp(False, 38)
F_CTA = fp(True, 150); F_CTA2 = fp(True, 56)
NAVY, TEAL, YEL, WHITE, MUTED, CARD = (10, 26, 58), (8, 58, 74), (255, 210, 63), (255, 255, 255), (120, 140, 178), (18, 43, 92)
base = Image.new('RGB', (W, H), NAVY)
bd = ImageDraw.Draw(base)
for y in range(H):
    k = y / H
    bd.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] + (TEAL[i] - NAVY[i]) * k) for i in range(3)))
_lg = Image.open(os.path.join(VROOT, 'Logo', 'vvisa-logo-v2.png')).convert('RGBA'); logo = Image.new('RGB', _lg.size, WHITE); logo.paste(_lg, mask=_lg.split()[3])
lw = 400; lh = int(logo.height * lw / logo.width)
logo = logo.resize((lw, lh))
base.paste(Image.new('RGB', (lw + 40, lh + 40), WHITE), (60, 60))
base.paste(logo, (80, 80))
def wrap(draw, items, font, maxw):
    lines, line = [], []
    for it in items:
        trial = ' '.join([x[0] for x in line] + [it[0]])
        if line and draw.textlength(trial, font=font) > maxw:
            lines.append(line); line = []
        line.append(it)
    if line: lines.append(line)
    return lines
def frame(t):
    img = base.copy(); d = ImageDraw.Draw(img)
    tag = 'DAY 20 · WORK ABROAD'
    tw = d.textlength(tag, font=F_TAG)
    d.rounded_rectangle([W - tw - 100, 80, W - 60, 80 + 80], radius=40, fill=YEL)
    d.text((W - 80 - tw, 98), tag, font=F_TAG, fill=NAVY)
    d.text((60, 560), 'JOB HUNTING ABROAD', font=F_HEAD, fill=YEL)
    d.text((60, 660), 'after graduation', font=F_SMALL, fill=WHITE)
    if t >= VO_END + 0.4:
        d.rounded_rectangle([60, 800, W - 60, 1560], radius=48, fill=CARD)
        s1 = 'DM START'
        d.text(((W - d.textlength(s1, font=F_CTA)) / 2, 900), s1, font=F_CTA, fill=YEL)
        s2 = 'to V-Visa, and we'
        d.text(((W - d.textlength(s2, font=F_CTA2)) / 2, 1140), s2, font=F_CTA2, fill=WHITE)
        s3 = 'will plan your job search'
        d.text(((W - d.textlength(s3, font=F_CTA2)) / 2, 1230), s3, font=F_CTA2, fill=WHITE)
        s4 = 'vvisa.in'
        d.text(((W - d.textlength(s4, font=F_CTA2)) / 2, 1370), s4, font=F_CTA2, fill=YEL)
    else:
        idx = max(i for i, st in enumerate(sent_start) if st - 0.15 <= t) if t >= sent_start[0] - 0.15 else None
        if idx is not None:
            slide = max(0.0, 1 - (t - (sent_start[idx] - 0.15)) / 0.25)
            top = 800 + int(slide * 50)
            lines = wrap(d, sents[idx], F_BODY, W - 240 - 100)
            lh2 = 110
            ch = len(lines) * lh2 + 100
            d.rounded_rectangle([60, top, W - 60, top + ch], radius=48, fill=CARD)
            y = top + 50
            for ln in lines:
                x = 110
                total = sum(d.textlength(w[0], font=F_BODY) for w in ln) + d.textlength(' ', font=F_BODY) * (len(ln) - 1)
                x = (W - total) / 2
                for w in ln:
                    lit = t >= w[1]
                    d.text((x, y), w[0], font=F_BODY, fill=YEL if lit else MUTED)
                    x += d.textlength(w[0] + ' ', font=F_BODY)
                y += lh2
    prog = min(1, t / T)
    d.rounded_rectangle([60, 1830, W - 60, 1850], radius=10, fill=(40, 62, 100))
    d.rounded_rectangle([60, 1830, 60 + int((W - 120) * prog), 1850], radius=10, fill=YEL)
    return img
silent = os.path.join(here, 'silent19.mp4')
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'veryfast', silent], stdin=subprocess.PIPE)
for f in range(int(round(T * FPS))):
    ff.stdin.write(frame(f / FPS).tobytes())
ff.stdin.close(); ff.wait()
print('silent frames done, T =', round(T, 2))
out = os.path.join(VROOT, 'Existing_Video', 'study-visa-day20_jobhunt.mp4')
fc = ("[3:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,highpass=f=80,equalizer=f=3500:t=o:w=1.5:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,apad,aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,asplit=2[vo][vsc];"
      "[1:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.42[m];[m][vsc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400[md];"
      "[2:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,volume=0.75[fx];"
      "[vo][md][fx]amix=inputs=3:duration=first,volume=3,atrim=0:%.2f,loudnorm=I=-14:TP=-1.5:LRA=11[a]" % T)
mixp = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', os.path.join(VROOT, '_work', 'music.flac'),
                       '-i', os.path.join(VROOT, '_work', 'sfx.flac'), '-i', os.path.join(here, 'vo19.mp3'),
                       '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', '%.2f' % T, out], capture_output=True, text=True)
print('mix rc', mixp.returncode, mixp.stderr[-400:])
cap = ("Job hunting abroad does not start on graduation day. Start applying 3 to 4 months before graduation, use your university career centre, "
       "and tailor your resume to that country's format. DM START or visit vvisa.in and we will help you build your job search plan.\n\n"
       "General information only. Visa decisions are made by the relevant embassy or authority. V-Visas does not guarantee approval.\n\n"
       "#studyabroad #studentvisa #bangalore #vvisa #internationaleducation")
open(os.path.join(VROOT, 'Existing_Video', 'study-visa-day20_jobhunt_caption.txt'), 'w').write(cap + '\n')
print('done')
