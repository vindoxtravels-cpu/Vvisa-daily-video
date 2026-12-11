#!/usr/bin/env python3
"""Kannada (Kanglish) storyboard -> kn/design/storyboard.json.  Run: python3 -I kn/make_storyboard_kn.py
Scene durations are ESTIMATED: each section of the script has a time window (from its [m:ss-m:ss] heading); scenes inside it
share the window by word-count weight. Replace with real timings once the dub exists (see kn/README.md)."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
LAY = {
 "A": [dict(id="main", x=96, y=340, w=1200, h=640)],
 "B": [dict(id="left", x=96, y=360, w=580, h=600), dict(id="right", x=720, y=360, w=580, h=600)],
 "C": [dict(id="card", x=96, y=360, w=860, h=620), dict(id="banner", x=1000, y=340, w=824, h=250)],
 "D": [dict(id="c1", x=96, y=420, w=380, h=520), dict(id="c2", x=510, y=420, w=380, h=520), dict(id="c3", x=924, y=420, w=380, h=520)],
 "E": [dict(id="top", x=96, y=340, w=1000, h=300), dict(id="bottom", x=96, y=680, w=1000, h=320), dict(id="chip", x=1200, y=330, w=620, h=200)],
 "G": [dict(id="card", x=96, y=330, w=1080, h=560), dict(id="side", x=1220, y=330, w=604, h=250)],
}
SECTIONS = [  # name, start, end (seconds, from the script headings)
 ("THE HOOK", 0, 25), ("THE REALITY", 25, 55), ("COURSE SELECTION", 55, 95), ("THE BIG CHANGE 2027", 95, 140),
 ("THE GRADUATION QUESTION", 140, 175), ("THE SOLUTION", 175, 210), ("THE ENDING", 210, 225)]
POSES = ["open_hands", "point_up", "idle", "thumbs_up", "shrug", "point_right"]
# (section idx, voiceover, headline, red word, tag, counter, layout, template, params, music intensity, sfx[(at, cue)])
S = [
 (0, "Degree complete. Australia dream. Admission kooda sikthu. Aadre… future plan ideya?", "Australia dream, plan ideya?", "plan", "// 01 · the hook", dict(label="YEAR", value="2027"), "A", "hero", {}, 4, [(.3,"pop"),(.55,"pop"),(1.75,"click")]),
 (0, "Australia hogodu easy antha ankondiddira? Aadre alli reach aadmele enu?", "Reach aadmele enu?", "enu", "// 02 · the question", dict(label="EASY?", value="???"), "B", "question", dict(big="?", chips=["Easy?", "Then what?"]), 4, [(.1,"card-slide"),(.7,"pop"),(1.4,"pop")]),
 (0, "Proper course selection illa. Career direction illa. Visa rules bagge complete information illa.", "Three things missing", "missing", "// 03 · what's missing", dict(label="MISSING", from_=0, to=3, steps=True), "A", "checklist",
  dict(title="before you fly", items=[["Proper course selection", "x"], ["Career direction", "x"], ["Visa rules information", "x"]]), 4, [(.1,"card-slide"),(.9,"stamp-soft"),(1.7,"stamp-soft"),(2.5,"stamp-soft")]),
 (0, "Ondu wrong decision… nimma foreign dream na expensive mistake aagi madbahudu. So, 2027 alli Australia hogodakku munche… idanna tilkolli!", "One wrong decision, costly mistake", "costly", "// 04 · the risk", dict(label="DREAM", value="AT RISK"), "A", "flow",
  dict(nodes=[["DREAM", "foreign degree", "ok"], ["WRONG DECISION", "one bad choice", "warn"], ["EXPENSIVE MISTAKE", "time + money", "bad"]]), 5, [(.1,"card-slide"),(1.2,"pop"),(2.4,"pop"),(3.6,"stamp")]),
 (1, "Prati student gu ondu dream irutte. Olley university. International exposure. Matte graduation aadmele successful career.", "Every student has a dream", "dream", "// 05 · the dream", dict(label="GOALS", from_=0, to=3, steps=True), "D", "steps",
  dict(items=[["University", "olley university"], ["Exposure", "international"], ["Career", "after graduation"]]), 3, [(.1,"pop"),(.24,"pop"),(.38,"pop"),(1.2,"pop"),(2.2,"pop"),(3.2,"ding")]),
 (1, "Aadre Australia reach aagodu matra success alla.", "Reaching Australia isn't success", "success", "// 06 · reality check", dict(label="LANDED", value="≠ DONE"), "B", "compare",
  dict(left=["REACHED", "Australia", "plane"], right=["SUCCESS", "career + plan", "star"], symbol="≠", chips=[]), 3, [(.1,"card-slide"),(1.0,"pop"),(1.6,"stamp")]),
 (1, "Course select madiddira? University bagge research madiddira? Living expenses calculate madiddira? Graduation aadmele enu madbeku antha plan ideya?", "Have you planned it?", "planned", "// 07 · ask yourself", dict(label="QUESTIONS", from_=0, to=4, steps=True), "A", "checklist",
  dict(title="honest check", items=[["Course selected?", "q"], ["University researched?", "q"], ["Living expenses calculated?", "q"], ["Post-study plan ready?", "q"]]), 3, [(.1,"card-slide"),(1.0,"pop"),(2.5,"pop"),(4.2,"pop"),(5.8,"pop")]),
 (1, "Because admission is just the beginning.", "Admission is just the beginning", "beginning", "// 08 · the beginning", dict(label="STEP", value="1 / 5"), "E", "progress",
  dict(labels=["ADMISSION", "VISA", "ARRIVE", "STUDY", "CAREER"], active=1), 4, [(.1,"pop"),(1.0,"sweep"),(2.0,"ding")]),
 (2, "Australia alli course selection andre just admission goskara alla. It's about your future.", "Course choice is your future", "future", "// 09 · course selection", dict(label="COURSE", value="→ FUTURE"), "A", "bigword",
  dict(words=["ADMISSION", "FUTURE"], sub="course selection isn't just for admission"), 3, [(.1,"card-slide"),(1.8,"sweep"),(2.1,"stamp-soft")]),
 (2, "Nimma previous education, select madiruva course mattu future career goals ivella logically connect agirbeku.", "Connect the dots", "dots", "// 10 · connect it", dict(label="LINKS", from_=0, to=3, steps=True), "A", "flow",
  dict(nodes=[["EDUCATION", "previous studies", "ok"], ["COURSE", "what you select", "ok"], ["CAREER GOAL", "where you're headed", "ok"]]), 3, [(.1,"card-slide"),(1.0,"pop"),(2.4,"pop"),(3.8,"ding")]),
 (2, "Genuine Student requirement alli kooda Australia yaake, ee course yaake, mattu nimma future plans enu antha explain madbekagutte.", "Genuine Student: explain why", "why", "// 11 · genuine student", dict(label="WHY", from_=0, to=3, steps=True), "B", "form",
  dict(title="GENUINE STUDENT", prompts=["Why Australia?", "Why this course?", "What are your future plans?"], answers=["Study quality + exposure.", "It fits my background.", "Career goal after graduation."]), 4, [(.1,"card-slide"),(.8,"type-tick"),(2.6,"type-tick"),(4.4,"type-tick"),(6.2,"ding")]),
 (2, "Random course selection? Proper explanation illa? Idu avoid madbekada risk.", "Random choice is a risk", "risk", "// 12 · avoid this", dict(label="RISK", value="HIGH"), "A", "stamp",
  dict(title="red flags", items=["Random course selection", "No proper explanation"], stamp="RISK"), 5, [(.1,"card-slide"),(1.0,"pop"),(1.8,"pop"),(2.8,"stamp")]),
 (2, "Course na purpose jothe select madi.", "Pick a course with purpose", "purpose", "// 13 · the fix", dict(label="AIM", value="PURPOSE"), "B", "target",
  dict(label="PURPOSE", sub="select the course with a purpose"), 4, [(.1,"card-slide"),(1.4,"pop"),(1.7,"ding")]),
 (3, "Iga 2027 ra important changes bagge maatadona. Australia student visa system alli university athava education provider change madodakke major changes bartive.", "2027: big changes coming", "changes", "// 14 · what's new", dict(label="YEAR", value="2027"), "B", "calendar",
  dict(from_="2026", to="2027", chips=["student visa", "provider change"]), 4, [(.1,"card-slide"),(1.0,"pop"),(1.8,"click"),(2.6,"pop")]),
 (3, "Iga, June 30, 2027 tanaka, most non-school students provider change madbekandre principal course alli 12 months complete madirbeku.", "Until June 30, 2027", "2027", "// 15 · until 30 june", dict(label="MONTHS", value="12"), "A", "timeline",
  dict(months=12, end="30 JUN 2027", note="12 months in your principal course before a provider change"), 4, [(.1,"card-slide"),(.9,"tick-run"),(6.0,"ding")]),
 (3, "Aadre July 1, 2027 inda new Student visa Transfer Stream introduce agalide.", "New Transfer Stream", "Transfer", "// 16 · from 1 july", dict(label="FROM", value="1 JUL 2027"), "B", "oldnew",
  dict(old=["UNTIL 30 JUN 2027", ["12 months rule", "provider change"]], new=["FROM 1 JUL 2027", ["Student visa", "Transfer Stream"]]), 4, [(.1,"card-slide"),(1.2,"sweep"),(2.0,"stamp")]),
 (3, "Andre enu? Nimma university change madbeku andre, new transfer visa grant aada mele matra hosa provider jothe studies start madbahudu.", "Visa granted first, then switch", "first,", "// 17 · how it works", dict(label="STEP", from_=0, to=3, steps=True), "A", "flow",
  dict(nodes=[["APPLY", "transfer visa", "ok"], ["GRANTED", "visa approved", "ok"], ["START", "new provider", "lock"]], gated=True), 4, [(.1,"card-slide"),(1.2,"pop"),(2.8,"ding"),(3.6,"unlock-click")]),
 (3, "So, university choose madodakku munche proper research madi. Because later nimma decision change madodu complicated agbahudu.", "Research before you choose", "Research", "// 18 · research first", dict(label="OPTIONS", from_=0, to=3, steps=True), "A", "cards",
  dict(items=["University A", "University B", "University C"], highlight=1, chip="changing later = complicated"), 4, [(.1,"card-slide"),(1.0,"pop"),(1.2,"pop"),(1.4,"pop"),(3.4,"ding")]),
 (4, "Iga innondu important question. Graduation aadmele Australia alli eshtu time irbahudu?", "How long can you stay?", "stay", "// 19 · after graduation", dict(label="STAY", value="? YEARS"), "B", "question",
  dict(big="?", chips=["after graduation", "how long?"]), 4, [(.1,"card-slide"),(.7,"pop"),(1.5,"pop")]),
 (4, "Eligible Indian graduates ge Temporary Graduate visa under generally: Bachelor's degree – 2 years. Master's degree – 3 years. Research Master's – 3 years. PhD – 4 years.", "Temporary Graduate visa", "Graduate", "// 20 · stay duration", dict(label="YEARS", from_=0, to=4, steps=True), "A", "bars",
  dict(title="temporary graduate visa · eligible indian graduates", rows=[["Bachelor's degree", 2], ["Master's degree", 3], ["Research Master's", 3], ["PhD", 4]]), 4, [(.1,"card-slide"),(2.5,"pop"),(4.6,"pop"),(6.8,"pop"),(9.0,"pop"),(10.5,"ding")]),
 (4, "Aadre ivu automatic guarantees alla. Eligibility conditions apply agutte.", "Not automatic", "automatic", "// 21 · fine print", dict(label="STATUS", value="CONDITIONS"), "A", "stamp",
  dict(title="graduate visa", items=["Eligibility conditions apply", "No automatic guarantee"], stamp="CONDITIONS APPLY"), 4, [(.1,"card-slide"),(1.0,"pop"),(1.8,"pop"),(2.8,"stamp")]),
 (4, "Matte ondu important vishaya… Degree sikthu andre job guarantee antha alla. Nimma skills, experience mattu career planning tumba important.", "Degree is not a job guarantee", "job", "// 22 · degree vs job", dict(label="MATTERS", value="SKILLS"), "B", "compare",
  dict(left=["DEGREE", "completed", "cap"], right=["JOB", "not guaranteed", "bag"], symbol="≠", chips=["skills", "experience", "career planning"]), 4, [(.1,"card-slide"),(1.0,"pop"),(1.6,"stamp"),(3.2,"pop"),(3.8,"pop"),(4.4,"pop")]),
 (5, "So, Australia hogodu wrong decision aa? Definitely alla.", "Wrong decision? No.", "No.", "// 23 · the answer", dict(label="WRONG?", value="NO"), "E", "bigword",
  dict(words=["WRONG DECISION?", "NO"], sub="definitely not", fast=True), 3, [(.1,"pop"),(1.0,"sweep"),(1.6,"unlock-click"),(1.9,"ding")]),
 (5, "Aadre proper planning illade hogodu matra wrong decision agbahudu.", "No plan is the real mistake", "mistake", "// 24 · plan or not", dict(label="PATH", value="CHOOSE"), "A", "paths",
  dict(a=["WITH A PLAN", "clear path to your goal"], b=["NO PLAN", "wrong decision"]), 4, [(.1,"card-slide"),(1.2,"sweep"),(2.4,"ding"),(3.0,"stamp-soft")]),
 (5, "Right university. Right course. Right documentation. Matte right guidance.", "Four things to get right", "right", "// 25 · the checklist", dict(label="RIGHT", from_=0, to=4, steps=True), "A", "checklist",
  dict(title="get these right", items=[["Right university", "ok"], ["Right course", "ok"], ["Right documentation", "ok"], ["Right guidance", "ok"]]), 3, [(.1,"card-slide"),(1.0,"pop"),(2.2,"pop"),(3.4,"pop"),(4.6,"pop"),(5.4,"ding")]),
 (5, "Ee journey alli V-Visa moolaka study-abroad guidance mattu application support bagge explore madbahudu.", "Explore guidance with V-Visa", "V-Visa", "// 26 · with v-visa", dict(label="SUPPORT", value="2 WAYS"), "A", "brand",
  dict(chips=["Study-abroad guidance", "Application support"]), 3, [(.1,"card-slide"),(1.1,"pop"),(1.9,"pop"),(2.8,"ding")]),
 (5, "Because dream idre saalalla… adakke proper plan kooda irbeku.", "Dream needs a plan", "plan", "// 27 · dream + plan", dict(label="FORMULA", value="D + P"), "A", "equation",
  dict(a="DREAM", b="PLAN", c="READY"), 4, [(.1,"card-slide"),(1.0,"pop"),(2.0,"pop"),(3.0,"ding")]),
 (6, "Iga nimma hatra ondu question… Australia yaake hogbeku antha ankondiddira? Education goskara, career goskara, athava international exposure goskara?", "Why Australia?", "Why", "// 28 · your answer", dict(label="CHOOSE", value="1 OF 3"), "B", "poll",
  dict(options=["Education", "Career", "International exposure"]), 4, [(.1,"card-slide"),(1.0,"pop"),(1.9,"pop"),(2.8,"pop")]),
 (6, "Comments alli heli. Matte innashtu study-abroad updates goskara V-Visa follow madi. Study abroad smart aagi madi. Blind aagi alla!", "Study abroad smart, not blind", "smart", "// 29 · v-visa", dict(label="FOLLOW", value="V-VISA"), "G", "endcard",
  dict(), 5, [(.1,"pop"),(.6,"pop"),(1.2,"bubble-pop"),(2.0,"pop"),(3.0,"click")]),
]
def wcount(t): return len(re.findall(r"\S+", t)) + 1.5 * len(re.findall(r"[.?!…]", t))
scenes = []; prev = None
for si, (name, a, b) in enumerate(SECTIONS):
    idx = [i for i, s in enumerate(S) if s[0] == si]; wts = [wcount(S[i][1]) for i in idx]; tot = sum(wts); t = a
    for k, i in enumerate(idx):
        s = S[i]; d = (b - a) * wts[k] / tot; e = b if k == len(idx) - 1 else round(t + d, 2)
        pose = [p for p in POSES if p != prev][i % (len(POSES) - 1)]; prev = pose
        scenes.append(dict(id=i + 1, section=name, start=round(t, 2), end=e, duration=round(e - t, 2), timing="ESTIMATED from section windows + word counts",
            voiceover=s[1], headline=s[2], red_italic_word=s[3], tag=s[4], counter=s[5], layout=s[6], template=s[7], p=s[8],
            graphic=dict(zones=LAY[s[6]]), pose=pose, music_intensity=s[9], sfx=[dict(at=x, cue=c) for x, c in s[10]],
            transition_out=dict(type="halftone-dot wipe", seconds=.4, centred_on=e)))
        t = e
total = scenes[-1]["end"]
out = dict(meta=dict(frame=[1920, 1080], fps=30, total_seconds=total, timing_source="estimated (no Kannada dub yet)", language="Kannada (Kanglish, Latin script)",
    notes=["Source: script/script_final copy.txt (copy in kn/script_kn_source.txt). On-screen figures/dates are taken verbatim from that script and are NOT fact-checked.",
           "Captions are the Kanglish words in Latin script as written in the script.", "Brand: V-Visa logo from ~/Desktop/V-VISA/Logo (copied to kn/assets)."]),
    layouts=LAY, scenes=scenes)
(HERE / "design/storyboard.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(scenes), "scenes,", total, "s")
for s in scenes: print(s["id"], s["start"], s["end"], s["duration"], s["template"], s["pose"])
