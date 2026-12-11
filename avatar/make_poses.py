#!/usr/bin/env python3
"""Build avatar pose SVGs from point_up.svg (shared body/head, different arms).
Run: python3 -I avatar/make_poses.py   then render PNGs with Chrome (see PROGRESS.md)."""
import re, pathlib
here = pathlib.Path(__file__).parent / "poses"
base = (here / "point_up.svg").read_text()
arm_re = re.compile(r'  <!-- (?:right arm|arms).*?</g>\n', re.S)
assert arm_re.search(base)

O, J, JD, SK = "#2A2024", "#1F6F6B", "#175653", "#E0AA84"

def sleeve(d, w=64):
    return (f'<path d="{d}" fill="none" stroke="{O}" stroke-width="{w+8}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{J}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

def cuff(x, y, rot):
    return f'<rect class="o" fill="#FBFAF7" x="{x-32}" y="{y-12}" width="64" height="26" transform="rotate({rot} {x} {y})"/>'

def open_hand(x, y, rot):
    """palm facing viewer, fingers up, centred at x,y (wrist)."""
    f = "".join(f'<rect class="o skin" x="{-30+i*15}" y="-86" width="14" height="{58 if i in (1,2) else 50}" rx="7" transform="translate(0,{0 if i in (1,2) else 6})"/>' for i in range(4))
    return (f'<g transform="translate({x} {y}) rotate({rot})">{f}'
            f'<rect class="o skin" x="-34" y="-42" width="68" height="54" rx="24"/>'
            f'<ellipse class="o skin" cx="-34" cy="-14" rx="12" ry="22" transform="rotate(35 -34 -14)"/></g>')

def thumbs_up(x, y, rot):
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect class="o skin" x="-34" y="-50" width="68" height="62" rx="24"/>'
            f'<rect class="o skin" x="-12" y="-96" width="24" height="56" rx="12"/>'
            f'<path d="M-30 -30 H30 M-30 -14 H30" stroke="{O}" stroke-width="3" opacity=".45"/></g>')

def fist(x, y, rot):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect class="o skin" x="-32" y="-44" width="64" height="56" rx="22"/></g>'

def point_hand(x, y, rot):
    """pointing hand showing ALL FOUR fingers: index extended, middle/ring/pinky curled
    (three separate finger pills), thumb across the front."""
    cols = [-34, -17, 0, 17]          # four 17-wide finger columns
    fing = f'<rect class="o skin" x="{cols[0]}" y="-112" width="20" height="96" rx="10"/>'   # index, up
    for c, h in zip(cols[1:], (34, 32, 28)):                                                # curled
        fing += f'<rect class="o skin" x="{c+1}" y="{-46}" width="18" height="{h}" rx="9"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot})">'
            f'<rect class="o skin" x="-34" y="-46" width="68" height="58" rx="20"/>'
            f'<rect x="-30" y="-20" width="60" height="30" fill="{SK}" opacity="0"/>' + fing +
            f'<path d="M-14 -46 V-18 M3 -46 V-18 M20 -46 V-18" stroke="{O}" stroke-width="3" opacity=".55"/>'
            f'<ellipse class="o skin" cx="-8" cy="-6" rx="24" ry="13" transform="rotate(-12 -8 -6)"/></g>')

POSES = {
 "point_up": (
    sleeve("M230 520 L112 574 L136 420") + cuff(136,422,6) + point_hand(136,410,6), None, None),
 "idle": ( sleeve("M205 505 L132 640") + sleeve("M395 505 L468 640"), None, None),
 "open_hands": (   # talking / explaining: both palms out
    sleeve("M205 520 L112 580 L100 470") + cuff(100,470,-6) + open_hand(100,462,-6) +
    sleeve("M395 520 L488 580 L500 470") + cuff(500,470,6) + open_hand(500,462,6), None, None),
 "thumbs_up": (
    sleeve("M205 510 L130 640") +
    sleeve("M395 520 L490 570 L492 440") + cuff(492,440,4) + thumbs_up(492,428,4), None, None),
 "shrug": (
    sleeve("M205 520 L96 548 L84 462") + cuff(84,462,-8) + open_hand(84,454,-8) +
    sleeve("M395 520 L504 548 L516 462") + cuff(516,462,8) + open_hand(516,454,8),
    # raised brows + flat mouth
    "shrug", None),
 "point_right": (
    sleeve("M205 510 L130 640") +
    sleeve("M395 520 L452 590 L496 540") + cuff(496,540,35) +
    point_hand(500,528,35), None, None),
}

for name, (arms, face, _) in POSES.items():
    svg = arm_re.sub("  <!-- arms -->\n  <g id=\"arm\">" + arms + "</g>\n", base)
    svg = svg.replace("point up", name.replace("_", " "))
    if face == "shrug":
        svg = svg.replace('d="M246 244 Q266 232 286 242"', 'd="M246 238 Q266 222 286 236"')
        svg = svg.replace('d="M314 242 Q334 232 354 244"', 'd="M314 236 Q334 222 354 238"')
        svg = re.sub(r'<g id="mouth">.*?</g>', '<g id="mouth"><path d="M278 340 Q300 350 322 340" fill="none" stroke="#2A2024" stroke-width="5" stroke-linecap="round"/></g>', svg, flags=re.S)
    (here / f"{name}.svg").write_text(svg)
    print("wrote", name)
