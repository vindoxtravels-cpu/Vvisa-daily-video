#!/usr/bin/env python3
"""Writes design/storyboard.json (validated). Timings are ESTIMATED until snap_storyboard.py is run on audio/voice.json."""
import json, pathlib, re
HERE = pathlib.Path(__file__).parent
FRAME = (1920, 1080)
AVATAR = dict(x=1400, y=600, w=460, h=480)          # keep-out
ANCHOR = dict(canvas_top_left=[1310, 560], canvas=[640, 520])

LAYOUTS = {
 "A_hero-card":      [dict(id="main", x=96, y=340, w=1200, h=640)],
 "B_two-cards":      [dict(id="left", x=96, y=360, w=580, h=600), dict(id="right", x=720, y=360, w=580, h=600)],
 "C_banner+card":    [dict(id="banner", x=1000, y=320, w=824, h=250), dict(id="card", x=96, y=360, w=860, h=620)],
 "D_triptych":       [dict(id="c1", x=96, y=420, w=380, h=520), dict(id="c2", x=510, y=420, w=380, h=520), dict(id="c3", x=924, y=420, w=380, h=520)],
 "E_stack":          [dict(id="top", x=96, y=340, w=1000, h=300), dict(id="bottom", x=96, y=680, w=1000, h=320), dict(id="chip", x=1200, y=330, w=620, h=240)],
 "F_diagram+callout":[dict(id="diagram", x=96, y=360, w=720, h=620), dict(id="callout", x=860, y=420, w=440, h=300), dict(id="chip", x=1450, y=330, w=374, h=220)],
 "G_end-card":       [dict(id="card", x=96, y=330, w=1080, h=560), dict(id="verify", x=96, y=930, w=700, h=60)],
}
HEADLINE = dict(x=96, y=100, w=1100, h=220); TAG = dict(x=96, y=54); COUNTER = dict(right=1824, y=54)

# (voiceover, headline, red, tag, counter, layout, graphic, pose, in, hold, out, transition, sfx, music)
S = [
 ("I'm Vinoth. Studying in Australia in 2027? Watch this before you pay.",
  "Studying in Australia in 2027?", "2027", "// 01 · the hook", dict(label="YEAR", value="2027"), "A_hero-card",
  "Isometric mini-illustration: graduation cap on a location pin over a simple Australia outline, a calendar page flipping to 2027, small price-tag floating beside it.",
  "open_hands", ("cards pop up with spring from bottom-left; headline words reveal one by one", .5), "pin bobs, calendar flips to 2027, avatar waves hands open", ("scale-down 94% + fade", .3),
  "halftone-dot wipe, left to right, large dots", [(0.0,"whoosh-soft"),(0.9,"pop")], 4),
 ("First, the student visa starts from twenty-five hundred dollars.",
  "The visa starts from $2,500", "$2,500", "// 02 · the visa fee", dict(label="FROM AUD", from_=0, to=2500, fmt="{:,}"), "B_two-cards",
  "Left: UI-mockup card 'Student visa (subclass 500)' with a price chip. Right: isometric price tag whose number counts up to 2,500.",
  "point_up", ("left card slides in from left, right card drops in 0.15 s later", .45), "price counts up and lands with a small bounce; chip pulses red once", ("slide out upward", .3),
  "halftone-dot wipe, bottom to top, medium dots", [(0.1,"card-slide"),(1.2,"tick-run"),(2.2,"ding")], 4),
 ("Second, show twenty-nine thousand seven hundred ten for a year's living costs.",
  "Show $29,710 for living costs", "$29,710", "// 03 · the funds", dict(label="LIVING COSTS AUD", from_=0, to=29710, fmt="{:,}"), "C_banner+card",
  "Banner (top right, above avatar): '12-month living costs' chip with number. Left card: bank-statement mockup with a progress bar filling, footnote rows 'course fees' and 'travel costs' added on top.",
  "idle", ("banner slides down from top, card rises from bottom", .45), "progress bar fills to full; two footnote rows tick in", ("fade + 20 px drift left", .3),
  "halftone-dot wipe, diagonal, small dots", [(0.1,"whoosh-soft"),(1.0,"tick-run"),(3.0,"ding")], 5),
 ("Third, health cover is compulsory for your whole stay.",
  "Health cover: whole stay, compulsory", "compulsory", "// 04 · health cover", dict(label="OSHC", value="WHOLE STAY"), "D_triptych",
  "Three UI cards: a shield with a plus (OSHC), a calendar bar spanning the whole stay, a small 'unless exempt' check-card.",
  "thumbs_up", ("three cards stagger in from bottom, 0.12 s apart", .5), "shield glows; calendar bar sweeps full width", ("cards sink and fade", .3),
  "halftone-dot wipe, right to left, large dots", [(0.1,"pop"),(0.25,"pop"),(0.4,"pop"),(1.3,"sweep")], 5),
 ("You might think there's a hard cap that blocks you. There isn't.",
  "No hard cap blocks you", "cap", "// 05 · the cap myth", dict(label="CAP", value="NONE"), "E_stack",
  "Top card: big 'HARD CAP?' text with a red X that wipes to 'NO'. Bottom card: line 'Genuine students who meet the requirements can still apply'. Chip top right: a locked padlock that clicks open.",
  "shrug", ("top card pops in, bottom card slides from left", .45), "red X draws over 'CAP', padlock opens", ("flip out on x axis", .3),
  "halftone-dot wipe, top to bottom, medium dots", [(0.1,"pop"),(1.8,"stamp-soft"),(2.4,"unlock-click")], 5),
 ("The two ninety-five thousand planning level only sets processing priority, for applications from outside Australia.",
  "295,000 sets processing priority", "priority", "// 06 · planning level", dict(label="2027 LEVEL", from_=0, to=295000, fmt="{:,}"), "F_diagram+callout",
  "Diagram: two lanes, a fast 'priority' lane and a slower lane, with a provider allocation meter filling; callout '2027 planning level 295,000'; chip 'outside Australia applications'.",
  "point_right", ("diagram draws lane lines left to right, callout pops", .5), "meter fills; dots in the fast lane speed up then the rest slow down; avatar points to the chip", ("lanes retract, fade", .3),
  "halftone-dot wipe, left to right, medium dots", [(0.1,"whoosh-soft"),(1.5,"tick-run"),(3.5,"pop")], 6),
 ("You must be a genuine student. Why this course, why this college, how it helps you.",
  "Prove you're a genuine student", "genuine", "// 07 · genuine student", dict(label="EACH ANSWER", value="150 WORDS"), "B_two-cards",
  "Left: application-form mockup with three prompt rows (why this course, why this college, how it helps you) that type themselves in. Right: magnifier over a checklist with a '150 words' chip.",
  "open_hands", ("form card slides in, rows type in one per ~1 s", .45), "typing cursor blinks; each row gets a green tick", ("rows collapse into the card, fade", .3),
  "halftone-dot wipe, bottom to top, large dots", [(0.1,"card-slide"),(1.0,"type-tick"),(2.6,"type-tick"),(4.0,"ding")], 6),
 ("You can work forty-eight hours a fortnight while classes run.",
  "48 hours a fortnight, in session", "fortnight", "// 08 · the work limit", dict(label="WORK LIMIT", value="48 H / FORTNIGHT"), "A_hero-card",
  "Hero card: two-week calendar grid with shaded 'in session' weekdays and a gauge dial sweeping to 48 h; small label 'in session only'.",
  "point_up", ("calendar grid builds cell by cell", .5), "gauge needle sweeps to 48 and locks; session days shade in", ("grid dissolves into dots", .3),
  "halftone-dot wipe, diagonal, medium dots", [(0.1,"whoosh-soft"),(1.2,"tick-run"),(2.6,"stamp")], 7),
 ("Applying from inside Australia? Certain applications now carry an extra onshore charge.",
  "Onshore applications: extra charge", "extra", "// 09 · onshore charge", dict(label="FROM", value="28 NOV 2026"), "C_banner+card",
  "Banner (top right): chip 'Onshore Application Charge' with the date '28 Nov 2026' and 'per person' (no dollar amount). Left card: isometric Australia outline with a pin inside and a '+' coin stack added to a visa card.",
  "shrug", ("banner slides in from right, card rises", .45), "coin stack lands on visa card with a bounce; pin pulses", ("fade + 20 px drift right", .3),
  "halftone-dot wipe, right to left, small dots", [(0.1,"whoosh-soft"),(1.4,"coin-drop"),(2.4,"ding")], 7),
 ("Add it all up before any deposit: tuition, living, flights, health cover.",
  "Add it all up first", "first", "// 10 · add it up", dict(label="TOTAL", value="= ?"), "D_triptych",
  "Three UI cards joined by plus signs: tuition + living; flights; health cover. A total bar underneath resolves from '?' to a stacked sum.",
  "idle", ("cards pop in left to right with plus signs between", .5), "total bar fills as each card lights up", ("cards slide together and fade", .3),
  "halftone-dot wipe, top to bottom, large dots", [(0.1,"pop"),(0.9,"pop"),(1.7,"pop"),(2.6,"sum-chime")], 8),
 ("And hold a valid Confirmation of Enrolment.",
  "Get your Confirmation of Enrolment", "Enrolment", "// 11 · enrolment", dict(label="CoE", value="VALID"), "E_stack",
  "Top card: CoE document mockup with a green 'VALID' stamp. Bottom card: checklist row 'course · college · dates'. Chip top right: a green tick badge.",
  "thumbs_up", ("document drops in with slight rotation, checklist slides from left", .45), "stamp thumps onto document; ticks appear in sequence", ("fade + scale 96%", .3),
  "halftone-dot wipe, left to right, medium dots", [(0.1,"pop"),(1.0,"stamp"),(1.5,"tick-run")], 7),
 ("Rules change, so confirm on the Home Affairs site. Comment AUSTRALIA for my checklist.",
  "Comment AUSTRALIA", "AUSTRALIA", "// 12 · verify", dict(label="CREATOR", value="VINOTH"), "G_end-card",
  "END CARD. Large card: 'Comment AUSTRALIA' with a comment-bubble icon; creator handle 'Vinoth' (@ handle to be confirmed by the creator) with small avatar mark; below, small mono line 'verify on immi.homeaffairs.gov.au'.",
  "open_hands", ("card pops in with spring; handle chip slides up 0.2 s later", .5), "comment bubble bounces gently; AUSTRALIA word pulses red italic", ("hold to final frame, 0.5 s fade to paper", .5),
  "halftone-dot fade to paper (end)", [(0.1,"pop"),(0.5,"ding"),(2.0,"bubble-pop")], 5),
]

def words(t): return len(re.findall(r"[A-Za-z0-9']+", t.replace("-", " ")))
GAP = .25; TOTAL = 48.0
nw = [words(s[0]) for s in S]
speak = TOTAL - GAP * (len(S) - 1)
t = 0.0; scenes = []
for i, s in enumerate(S):
    dur = speak * nw[i] / sum(nw) + (GAP if i < len(S) - 1 else 0)
    start, end = round(t, 2), round(t + dur, 2) if i < len(S) - 1 else TOTAL
    t = end
    (vo, head, red, tag, ctr, lay, gdesc, pose, mi, mh, mo, trans, sfx, mus) = s
    assert red.lower() in head.lower(), (i, red, head)
    assert len(head.split()) <= 6, head
    scenes.append(dict(
        id=i + 1, start=start, end=end, duration=round(end - start, 2), timing="estimated",
        voiceover=vo, headline=head, red_italic_word=red, tag=tag, counter=ctr,
        layout=lay, graphic=dict(description=gdesc, zones=LAYOUTS[lay]), pose=pose,
        motion=dict(**{"in": dict(desc=mi[0], seconds=mi[1]), "hold": mh, "out": dict(desc=mo[0], seconds=mo[1])}),
        transition_out=dict(type=trans, seconds=.4, centred_on=end),
        sfx=[dict(at=round(a, 2), cue=c) for a, c in sfx], music_intensity=mus))

def hit(a, b): return not (a["x"] + a["w"] <= b["x"] or b["x"] + b["w"] <= a["x"] or a["y"] + a["h"] <= b["y"] or b["y"] + b["h"] <= a["y"])
for sc in scenes:
    for z in sc["graphic"]["zones"]:
        assert not hit(z, AVATAR), f"scene {sc['id']} zone {z['id']} hits avatar zone"
        assert 0 <= z["x"] and z["x"] + z["w"] <= 1824 and z["y"] >= 320 and z["y"] + z["h"] <= 1026 + 24, (sc["id"], z)
for a, b in zip(scenes, scenes[1:]):
    assert a["layout"] != b["layout"], f"scenes {a['id']},{b['id']} share layout"
    assert a["pose"] != b["pose"], f"scenes {a['id']},{b['id']} share pose"
assert "Comment AUSTRALIA" in scenes[-1]["headline"]

out = dict(
  meta=dict(frame=FRAME, fps=30, total_seconds=TOTAL, timing_source="estimated (no audio/voice.json yet) - run design/snap_storyboard.py when it exists",
            sources=["BRIEF.md", "design/STYLE.md", "script/script.md (script_final.txt)"],
            layout_rules=dict(margins_px=dict(left_right=96, top_bottom=54), tag=TAG, headline=HEADLINE, counter=COUNTER,
                              avatar_zone=AVATAR, avatar_anchor=ANCHOR, graphics_min_y=320),
            notes=["Scenes follow the 12 script lines; a scene ends where its last sentence ends.",
                   "Scenes 6 and 7 run ~5 s because each is one long sentence group; split with a mid-scene beat, not a new scene.",
                   "Counter numbers use only fact-checked figures (see script/script.md); the onshore charge has no dollar amount.",
                   "Creator handle shown as 'Vinoth'; the exact @ handle needs creator confirmation."]),
  layouts=LAYOUTS, scenes=scenes)
(HERE / "storyboard.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))
for sc in scenes: print(sc["id"], sc["start"], sc["end"], sc["duration"], sc["layout"], sc["pose"])
