#!/usr/bin/env python3
"""8-minute video (Hinglish script) -> au8/design/storyboard.json.  Run: python3 -I au8/make_storyboard_au8.py
Scenes are defined by the first words of each chunk of script/8min_script.txt; chunk text is sliced from the script itself.
Timings are placeholders (proportional to word count) until au8/align_au8.py + au8/retime_au8.py place them from the audio."""
import json, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent
SCRIPT = (ROOT / 'script/8min_script.txt').read_text()
LAY = {
 "A": [dict(id="main", x=96, y=340, w=1200, h=640)],
 "B": [dict(id="left", x=96, y=360, w=580, h=600), dict(id="right", x=720, y=360, w=580, h=600)],
 "D": [dict(id="c1", x=96, y=420, w=380, h=520), dict(id="c2", x=510, y=420, w=380, h=520), dict(id="c3", x=924, y=420, w=380, h=520)],
 "E": [dict(id="top", x=96, y=340, w=1000, h=300), dict(id="bottom", x=96, y=680, w=1000, h=320), dict(id="chip", x=1200, y=330, w=620, h=200)],
}
TPL_LAYOUT = dict(checklist="A", flow="A", steps="D", compare="B", question="B", progress="E", bigword="A", form="B", stamp="A", target="B", calendar="B", timeline="A", oldnew="B",
                  cards="A", bars="A", paths="A", brand="A", equation="A", poll="B", endcard="A", stat="A", countries="A", cta="A", scale="A", quote="A", tiles="A", gauge="A", docs="B")
POSES = ["open_hands", "point_up", "idle", "thumbs_up", "shrug", "point_right"]
C = lambda l, v: dict(label=l, value=v)
ok = lambda *t: [[x, "ok"] for x in t]
# (chunk start words, template, headline, red word, tag, counter, params)
S = [
 ("Dekho, USA mein pehle", "stat", "USA: 1,50,000 students", "1,50,000", "usa", C("USA", "1,50,000"), dict(label="indian students · usa · earlier", to=150000, indian=True, sub="used to go to the USA", trend="down")),
 ("but abhi visa uncertainty", "stamp", "Visa uncertainty hits hard", "uncertainty", "usa today", None, dict(title="usa today", items=["Visa uncertainty", "Students face difficulties"], stamp="UNCERTAIN")),
 ("Canada mein bhi almost", "stat", "Canada: 1,50,000 too", "1,50,000", "canada", C("CANADA", "1,50,000"), dict(label="indian students · canada · earlier", to=150000, indian=True, sub="almost this many went to Canada", trend="down")),
 ("lekin ab wahan bhi", "stat", "Canada numbers are falling", "falling", "canada today", None, dict(label="indian students · canada · now", text="DECREASING", sub="fewer Indian students every year", trend="down")),
 ("UK abhi bhi ek popular", "countries", "UK is still popular", "popular", "destinations", None, dict(title="where indian students go", rows=[["USA", "visa uncertainty", "down"], ["CANADA", "numbers decreasing", "down"], ["UK", "still popular", "up"]])),
 ("But what about Australia?", "question", "But what about Australia?", "Australia?", "the big question", C("NEXT", "AUSTRALIA"), dict(big="?", chips=["Australia?", "what about it"])),
 ("Australia pehle Indian students ke liye fourth-largest", "stat", "Australia was number four", "four", "australia then", C("RANK", "#4"), dict(label="study destination · indian students", to=4, prefix="#", sub="fourth-largest study destination earlier", trend="flat", icon="globe")),
 ("aur abhi iska demand", "stat", "Demand is multifold up", "multifold", "australia now", None, dict(label="australia demand · now", text="MULTIFOLD", sub="demand is increasing fast", trend="up")),
 ("So, should you study in Australia in 2027?", "bigword", "Study in Australia in 2027?", "2027?", "the question", C("YEAR", "2027"), dict(words=["SHOULD YOU GO?", "2027"], sub="study in Australia in 2027", fast=True)),
 ("Wahan kya scope", "target", "What is the scope there?", "scope", "scope", None, dict(label="SCOPE", sub="what scope will Australia have?")),
 ("Sabse pehle ek important", "bigword", "First, one key point", "key", "point one", None, dict(words=["FIRST", "KEY POINT"], sub="an important thing to understand")),
 ("Aaj ke time pe", "gauge", "Every country is getting strict", "strict", "visa rules", None, dict(label="visa process strictness", level=.85, tag="STRICT", sub="every country is tightening its visa process")),
 ("UK mein post-study work visa", "oldnew", "UK: 2 years to 18 months", "18", "uk", C("UK", "PSW CUT"), dict(old=["POST-STUDY WORK VISA", ["2 years", "earlier"]], new=["ANNOUNCED", ["18 months", "reduced"]])),
 ("aur indefinite leave", "oldnew", "UK: 5 years to 10 years", "10", "uk", None, dict(old=["INDEFINITE LEAVE", ["5 years", "today"]], new=["PROPOSAL", ["10 years", "being discussed"]])),
 ("Canada bhi ab pehle", "stamp", "Canada is less welcoming", "less", "canada", None, dict(title="canada", items=["Fewer international students welcomed"], stamp="LIMITED")),
 ("Europe mein bahut saare", "stat", "Europe: many Indian students", "many", "europe", C("EUROPE", "MANY"), dict(label="indian students · europe", text="MANY", sub="a lot of Indian students are going", trend="up")),
 ("but wahan bhi immigration", "stamp", "Europe rules are stricter", "stricter", "europe", None, dict(title="europe", items=["Immigration rules getting stricter"], stamp="STRICTER")),
 ("USA ka situation", "quote", "USA: you already know", "know", "usa", None, dict(text="USA ka situation toh aapko already pata hai", hl="already", label="usa", sub="")),
 ("Ab agar Australia ki baat karein", "bigword", "Australia: genuine students only", "genuine", "australia", None, dict(words=["AUSTRALIA TOO", "GENUINE ONLY"], sub="the government wants only genuine students")),
 ("ki sirf genuine students", "target", "Only genuine students", "genuine", "australia", None, dict(label="GENUINE", sub="only genuine students should enter")),
 ("Iske liye Australia ke study visa", "bigword", "A major visa change", "major", "visa change", None, dict(words=["STUDY VISA", "MAJOR CHANGE"], sub="a major change in the Australian study visa process")),
 ("which is the shift", "oldnew", "GTE becomes Genuine Student", "Genuine", "gte → gs", C("SHIFT", "GTE→GS"), dict(old=["BEFORE", ["Genuine", "Temporary Entrant"]], new=["NOW", ["Genuine Student", "requirement"]])),
 ("Ab Genuine Student requirement mein actually", "question", "What is actually checked?", "checked?", "genuine student", None, dict(big="?", chips=["Genuine Student", "what is checked?"])),
 ("Mainly teen important", "steps", "Three things are checked", "Three", "the 3 checks", C("CHECKS", "3"), dict(icons=["building", "flag", "cap"], items=[["Education", "your background"], ["Career plans", "your future"], ["Course", "what you pursue"]])),
 ("Ye teeno cheezein", "flow", "All three must align", "align", "align them", None, dict(nodes=[["BACKGROUND", "education", "ok"], ["CAREER PLANS", "future", "ok"], ["COURSE", "in Australia", "ok"]])),
 ("Pehle students different", "cards", "Before: any course worked", "any", "earlier", None, dict(items=["Course A", "Course B", "Course C"], highlight=1, chip="different courses, easy planning")),
 ("but ab visa assessment", "gauge", "Now assessment is strict", "strict", "now", None, dict(label="visa assessment", level=.9, tag="STRICT", sub="visa assessment has become much stricter")),
 ("Rejections increase", "stat", "Rejections are rising", "Rejections", "why it matters", C("REJECTIONS", "UP"), dict(label="visa rejections", text="REJECTIONS", sub="Genuine Student requirement is now very important", trend="up")),
 ("Agar aapko is process mein help chahiye", "quote", "Get experienced guidance", "experienced", "need help?", None, dict(text="Take guidance from an experienced consultant", hl="experienced", label="need help?", sub="")),
 ("jo aapka profile properly", "checklist", "What a good consultant does", "consultant", "what they do", C("TASKS", "3"), dict(title="a good consultant", items=ok("Evaluates your profile properly", "Helps with university admission", "Prepares your visa accurately"))),
 ("Ek aur important baat, agar aap Australia ja rahe ho", "cards", "Choose your university carefully", "carefully", "university", None, dict(items=["University A", "University B", "University C"], highlight=1, chip="choose carefully")),
 ("Aapki university aur course ki credibility", "compare", "University + course credibility", "credibility", "credibility", None, dict(left=["UNIVERSITY", "credibility", "building"], right=["COURSE", "credibility", "clip"], symbol="+", chips=[])),
 ("Sirf paisa bachane ke liye kisi bhi random", "stamp", "Don't pick a random university", "random", "don't", None, dict(title="don't do this", items=["Random university just to save money"], stamp="DON'T")),
 ("Always focus on a good university", "equation", "Good university, right course", "right", "do this", None, dict(a="GOOD UNIVERSITY", b="RIGHT COURSE", c="CAREER GOALS")),
 ("Australia mein second major change", "bigword", "Second change: fees and funds", "fees", "change #2", C("CHANGE", "#2"), dict(words=["SECOND CHANGE", "FEES + FUNDS"], sub="student visa fees and financial requirements")),
 ("Student visa application fees", "stat", "Student visa fee: AUD 2,000", "2,000", "visa fee", C("VISA FEE", "AUD 2,000"), dict(label="student visa application fee · approx.", to=2000, prefix="AUD ", sub="application fee has increased", trend="up")),
 ("Iske saath living expenses", "stat", "Show funds: AUD 29,000", "29,000", "living funds", C("FUNDS", "AUD 29,000"), dict(label="funds to demonstrate · approx.", to=29000, prefix="AUD ", sub="for living expenses", trend="up")),
 ("So, financial planning", "quote", "Plan your finances first", "finances", "money first", None, dict(text="Financial planning before you fly is very important", hl="Financial planning", label="before you fly", sub="")),
 ("Australia education ke terms mein", "gauge", "Australia is expensive", "expensive", "the cost", None, dict(label="cost of education", level=.85, tag="EXPENSIVE", sub="comparatively expensive in education terms")),
 ("But agar aap investment aur returns", "steps", "But the returns are attractive", "returns", "the returns", C("RETURNS", "3"), dict(icons=["bag", "cal", "flag"], items=[["Jobs", "job opportunities"], ["Post-study work", "work options"], ["PR", "permanent residency"]])),
 ("Salaries bhi UK", "compare", "Salaries can be competitive", "competitive", "salaries", None, dict(left=["AUSTRALIA", "salaries", "coin"], right=["UK + OTHERS", "salaries", "coin"], symbol="≈", chips=[])),
 ("Isi wajah se Australia mein overall", "stat", "Overall expenditure is higher", "higher", "total cost", None, dict(label="overall expenditure", text="HIGHER", sub="that is why the total spend is higher", trend="up")),
 ("Especially agar aap 2-year", "stat", "A 2-year master's degree", "2-year", "master's", C("MASTER'S", "2 YRS"), dict(label="master's degree", to=2, suffix=" YEARS", sub="if you pursue a 2-year master's", trend="flat", icon="cap")),
 ("toh tuition fees aur living expenses dono", "equation", "Calculate tuition + living", "Calculate", "do the maths", None, dict(a="TUITION FEES", b="LIVING EXPENSES", c="TOTAL COST")),
 ("Also, itni saari information", "cta", "Subscribe!", "Subscribe!", "quick ask", C("SUBSCRIBE", "NOW"), dict(kind="sub", title="itni saari information... ek subscribe toh banta hai na", sub="subscribe to the channel")),
 ("Aapke future ke liye itni important", "cta", "Don't forget to subscribe", "subscribe", "don't forget", None, dict(kind="sub", dark=True, title="Channel ko subscribe karna mat bhoolna", sub="important info for your future")),
 ("Ab Australia ka next important update", "bigword", "Next update: MD115", "MD115", "update", C("UPDATE", "MD115"), dict(words=["NEXT UPDATE", "MD115"], sub="Ministerial Direction 115")),
 ("Indian students ke liye Australia ke student visa rejections", "stamp", "Rejections are a concern", "concern", "md115", None, dict(title="indian students", items=["Student visa rejections are a big concern"], stamp="CONCERN")),
 ("Ab visa assessment mein mainly do", "question", "Two factors matter", "Two", "visa assessment", C("FACTORS", "2"), dict(big="2", chips=["factors", "in visa assessment"])),
 ("First, aapke country ka risk level", "gauge", "Factor 1: country risk level", "country", "factor 1", None, dict(label="factor 1 · your country's risk level", level=.8, tag="RISK", sub="the risk level of your country")),
 ("aur second, aap jis education provider", "cards", "Factor 2: provider risk profile", "provider", "factor 2", None, dict(items=["Provider A", "Provider B", "Provider C"], highlight=1, chip="ranking + risk profile")),
 ("India ko high-risk", "gauge", "India: high-risk category", "high-risk", "india", C("INDIA", "HIGH RISK"), dict(label="india · risk category", level=.95, tag="HIGH", sub="India is classified as high-risk")),
 ("which means Indian students ko visa application", "flow", "So prepare with extra care", "extra", "extra care", None, dict(nodes=[["PREPARE", "visa application", "ok"], ["EXTRA CARE", "every detail", "warn"], ["SUBMIT", "when ready", "ok"]])),
 ("Lekin iska matlab", "bigword", "Impossible? No.", "No.", "relax", None, dict(words=["IMPOSSIBLE?", "NO"], sub="Australia is still possible", fast=True)),
 ("Aapki university selection, academic background", "tiles", "What really matters", "matters", "what matters", C("MATTERS", "4"), dict(title="what matters now", items=[["University selection", "building"], ["Academic background", "cap"], ["Financial documents", "doc"], ["Overall profile", "person"]])),
 ("Especially ITRs", "docs", "ITRs matter a lot", "ITRs", "itr", C("DOC", "ITR"), dict(big="ITR", sub="Income Tax Returns play an important role", docs=["ITR", "Income Tax Return", "Financial proof"])),
 ("So, agar aap Australia ke liye planning", "checklist", "Keep documents ready", "ready", "do this now", None, dict(title="plan ahead", items=ok("Planning for Australia", "Maintain financial documents", "Keep them in order, early"))),
 ("Ab baat karte hain Australia ke ek sabse attractive", "bigword", "The best benefit: post-study work", "post-study", "top benefit", None, dict(words=["TOP BENEFIT", "POST-STUDY WORK"], sub="the post-study work visa")),
 ("Australia mein eligible master's", "stat", "Master's: 2 to 3 years", "2", "work rights", C("PSW", "2–3 YRS"), dict(label="post-study work · eligible master's graduates", text="2–3 YEARS", sub="generally, post-study work opportunities", trend="up")),
 ("depending on their qualification", "checklist", "Depends on your eligibility", "eligibility", "conditions", None, dict(title="it depends on", items=[["Your qualification", "w"], ["Your eligibility", "w"]])),
 ("Agar aap regional areas mein study", "stat", "Regional areas: extra years", "extra", "regional", C("REGIONAL", "EXTRA"), dict(label="regional areas", text="EXTRA TIME", sub="additional post-study work opportunities", trend="up")),
 ("subject to the applicable", "stamp", "Subject to visa conditions", "conditions", "fine print", None, dict(title="regional areas", items=["Subject to applicable visa conditions"], stamp="CONDITIONS", mark="w")),
 ("Iska benefit ye hai", "flow", "More time to gain experience", "experience", "the benefit", None, dict(nodes=[["STUDY", "in Australia", "ok"], ["WORK", "extra time", "ok"], ["EXPERIENCE", "gained", "ok"]])),
 ("Regional areas abhi bhi", "stat", "Skilled people are in demand", "demand", "demand", None, dict(label="regional areas · skilled professionals", text="IN DEMAND", sub="regional areas are still developing", trend="up")),
 ("So, agar aap regional universities", "target", "Consider regional universities", "regional", "opportunity", None, dict(label="REGIONAL", sub="a good opportunity for you")),
 ("Ab baat karte hain ki Australia mein kis type", "question", "Which degree to pursue?", "degree", "which degree", None, dict(big="?", chips=["Which degree?", "in Australia"])),
 ("Overall, aapko Australia mein different fields", "stat", "Many good options", "options", "options", None, dict(label="different fields", text="OPTIONS", sub="plenty of good options in different fields", trend="up")),
 ("Whether you're planning for IT", "tiles", "IT, Engineering, Business, Health", "Health", "fields", C("FIELDS", "4+"), dict(title="popular fields", items=[["IT", "laptop"], ["Engineering", "gear"], ["Business", "bag"], ["Healthcare", "heart"]])),
 ("sabse important hai ki aapka course", "flow", "Course must match your plans", "match", "the rule", None, dict(nodes=[["PREVIOUS EDUCATION", "your base", "ok"], ["COURSE", "must align", "ok"], ["FUTURE CAREER", "your goal", "ok"]])),
 ("Aap comment section", "poll", "Tell me in the comments", "comments", "comments", C("COMMENT", "BELOW"), dict(q=["COMMENT", "BELOW"], options=["Your field", "Academic grades", "Educational background"])),
 ("aapke academic grades", "checklist", "Share these three things", "three", "tell me", None, dict(title="comment these", items=[["Which field?", "q"], ["Your academic grades?", "q"], ["Educational background?", "q"]])),
 ("Isse aapko decide", "compare", "Right destination for you?", "Right", "decide", None, dict(left=["AUSTRALIA", "right for you?", "plane"], right=["DECIDE", "with the help", "check"], symbol="?", chips=[])),
 ("Overall, agar aapke paas sufficient budget", "equation", "Budget + Australia = good", "good", "verdict", None, dict(a="SUFFICIENT BUDGET", b="AUSTRALIA", c="WORTH CONSIDERING")),
 ("Yahan English-speaking environment", "checklist", "Why Australia works", "works", "the pros", C("PROS", "4"), dict(title="australia has", items=ok("English-speaking environment", "Good universities", "Employment opportunities", "Post-study work options"))),
 ("Lekin agar aapka budget limited", "compare", "Limited budget? Try Germany", "Germany", "alternative", None, dict(left=["LIMITED BUDGET", "tight money", "coin"], right=["GERMANY", "amazing alternative", "flag"], symbol="→", chips=[])),
 ("Europe mein bhi aapko bahut", "tiles", "Europe has excellent options", "excellent", "europe", None, dict(title="europe", items=[["Excellent education", "cap"], ["Many options", "globe"], ["Opportunities", "star"]])),
 ("Lekin ek important baat main hamesha", "quote", "What I always tell students", "always", "my advice", None, dict(text="Ek important baat jo main hamesha students ko bolta hoon", hl="hamesha", label="my advice", sub="")),
 ("Sirf paisa bachane ke liye apne life", "scale", "Don't trade your best chances", "best", "think", None, dict(left="SAVING MONEY", right="BEST OPPORTUNITIES", win="right")),
 ("Master's degree probably", "stat", "Master's may be your last degree", "last", "think long-term", C("MASTER'S", "LAST?"), dict(label="master's degree", text="LAST DEGREE", sub="probably your last academic degree", trend="flat", icon="cap")),
 ("Uske baad aap apne professional", "flow", "Then you enter your career", "career", "next", None, dict(nodes=[["MASTER'S", "last degree", "ok"], ["PROFESSIONAL CAREER", "you enter", "ok"]])),
 ("So, jis country mein", "tiles", "Understand the country first", "country", "know where", None, dict(title="understand properly", items=[["Language", "book"], ["Culture", "globe"], ["Career opportunities", "bag"]])),
 ("For example, agar aap Germany jaana", "question", "Germany? Then language!", "language!", "example", None, dict(big="?", chips=["Going to Germany?", "what about German?"])),
 ("but German language", "stamp", "No interest in German?", "German?", "example", None, dict(title="german language", items=["No interest in learning it"], stamp="PROBLEM")),
 ("toh future mein aapko difficulties", "paths", "Future difficulties", "difficulties", "the result", None, dict(a=["LEARN THE LANGUAGE", "smoother path"], b=["SKIP THE LANGUAGE", "difficulties ahead"])),
 ("But agar aap apni poori life", "target", "A lifetime in English?", "English?", "the other side", None, dict(label="ENGLISH", sub="your whole life in an English-speaking environment")),
 ("toh Australia ek very good option", "stat", "Australia: a very good option", "very", "verdict", C("AUSTRALIA", "GOOD"), dict(label="australia", text="VERY GOOD", sub="a very good option for you", trend="up")),
 ("At the same time", "gauge", "But it will be expensive", "expensive", "reality", None, dict(label="cost", level=.9, tag="EXPENSIVE", sub="Australia is going to be expensive")),
 ("Agar aap Australia mein study karne ka plan", "progress", "Plan your journey", "journey", "journey", C("STEP", "1 / 5"), dict(labels=["PLAN", "SHORTLIST", "ADMISSION", "VISA", "FLY"], active=1, msg=["Plan it", "step by step"])),
 ("toh experienced counsellors", "quote", "Get proper guidance", "guidance", "counsellors", None, dict(text="Experienced counsellors se proper guidance lena important hai", hl="experienced", label="counsellors", sub="")),
 ("Aap apni profile evaluate", "checklist", "Counsellors can help you", "help", "how they help", C("HELP", "3"), dict(title="with a counsellor", items=ok("Evaluate your profile", "Shortlist suitable universities", "Guidance for admission + visa"))),
 ("Lekin jab main kehta hoon", "bigword", "Expensive? Remember this", "Remember", "remember", None, dict(words=["AUSTRALIA IS EXPENSIVE", "REMEMBER THIS"], sub="one thing, always")),
 ("do not be penny-wise", "quote", "Don't be penny-wise", "dollar-foolish", "golden rule", C("RULE", "#1"), dict(text="Do not be penny-wise and dollar-foolish", hl="dollar-foolish", label="the golden rule", sub="")),
 ("Maine bahut saare students", "stat", "Saving only 10–15 lakh", "10–15", "the trap", C("SAVING", "10–15 L"), dict(label="rupees saved · students I have seen", text="10–15 LAKH", sub="saved by compromising on quality", trend="down")),
 ("apni university aur course quality", "stamp", "Quality gets compromised", "compromised", "the cost", None, dict(title="what they give up", items=["University quality", "Course quality"], stamp="COMPROMISED")),
 ("Unhe lagta hai", "cards", "A cheaper university?", "cheaper", "the thought", None, dict(items=["Cheaper uni", "Cheapest uni", "Cheap uni"], highlight=1, chip="they think it saves a lot")),
 ("toh unka bahut paisa", "stat", "A lot of money saved?", "saved?", "the thought", None, dict(label="the belief", text="SAVED?", sub="they think a lot of money will be saved", trend="up")),
 ("But ek baar socho", "flow", "Invest it in a good course", "Invest", "think again", None, dict(nodes=[["10–15 LAKH", "same money", "warn"], ["GOOD UNIVERSITY", "good course", "ok"]])),
 ("toh uska long-term return", "scale", "Long-term return wins", "return", "the maths", None, dict(left="SHORT-TERM SAVINGS", right="LONG-TERM RETURNS", win="right")),
 ("A good university aur a good degree", "equation", "Good uni + degree = better chances", "better", "opportunities", None, dict(a="GOOD UNIVERSITY", b="GOOD DEGREE", c="BETTER OPPORTUNITIES")),
 ("Aapko better exposure", "steps", "Exposure, connections, pay", "pay", "what you get", C("BENEFITS", "3"), dict(icons=["globe", "bag", "star"], items=[["Exposure", "better exposure"], ["Connections", "industry"], ["Higher pay", "potentially"]])),
 ("So, yahan pe sirf short-term", "compare", "Think long-term, not short", "long-term", "think", None, dict(left=["SHORT-TERM", "savings", "coin"], right=["LONG-TERM", "returns", "star"], symbol="+", chips=[])),
 ("Main ye nahi keh raha", "stamp", "I'm not saying waste money", "waste", "not saying", None, dict(title="to be clear", items=["Spend money unnecessarily"], stamp="NOT THIS")),
 ("Obviously, expenses control", "quote", "Control your expenses", "Control", "yes, but", None, dict(text="Expenses control karna bahut important hai", hl="important", label="obviously", sub="")),
 ("But expenses save karne", "scale", "Don't compromise your future", "future", "careful", None, dict(left="EXPENSES SAVED", right="YOUR FUTURE", win="right")),
 ("Aaj se 10 saal baad", "stat", "In 10 years, a small amount", "10", "10 years later", C("LATER", "10 YRS"), dict(label="10 years from today", to=10, suffix=" YEARS", sub="10–15 lakh may not feel so significant", trend="flat", icon="clock")),
 ("but aaj liya hua", "flow", "A wrong decision stays with you", "wrong", "today's choice", None, dict(nodes=[["WRONG DECISION", "taken today", "warn"], ["LONG-TERM EFFECT", "on your career", "bad"]])),
 ("So, think about your future.", "bigword", "Think about your future", "future", "think", None, dict(words=["THINK", "YOUR FUTURE"], sub="your decision, your life", fast=True)),
 ("Aapki life bahut lambi", "steps", "Life is long, time is plenty", "plenty", "perspective", C("LIFE", "LONG"), dict(icons=["person", "bag", "clock"], items=[["Life", "very long"], ["Career", "build it"], ["Time", "plenty"]])),
 ("Please make decisions", "target", "Create better opportunities", "better", "decide well", None, dict(label="BETTER", sub="make decisions that create better opportunities")),
 ("Lekin main ye bhi understand", "stat", "Not everyone can afford it", "afford", "honestly", None, dict(label="australia · affordability", text="NOT FOR ALL", sub="every student cannot afford Australia", trend="flat", icon="coin")),
 ("Aur un students ke liye Germany", "bigword", "For them, Germany is amazing", "Germany", "germany", C("GERMANY", "AMAZING"), dict(words=["ALTERNATIVE", "GERMANY"], sub="an amazing option")),
 ("jahan public universities", "checklist", "Public universities, low fees", "low", "why germany", None, dict(title="germany offers", items=ok("Public universities", "Comparatively low tuition fees", "Quality education opportunities"))),
 ("Agar aap Germany mein study karna", "question", "Studying in Germany?", "Germany?", "germany", None, dict(big="?", chips=["Germany?", "I have it covered"])),
 ("toh maine already ek complete video", "cta", "Watch my Germany video", "Germany", "watch next", C("NEXT", "VIDEO"), dict(kind="video", title="Complete Germany video", sub="already made · link on screen")),
 ("jisme explain kiya hai", "stat", "How to start applications", "start", "germany", None, dict(label="german university applications", text="HOW TO START", sub="explained step by step in that video", trend="flat", icon="play")),
]
# --- slice the script at the chunk markers ---
norm = lambda t: re.sub(r'\s+', ' ', t.strip())
txt = norm(SCRIPT); pos = 0; starts = []
for ent in S:
    i = txt.find(ent[0], pos)
    if i < 0: raise SystemExit(f'marker not found after char {pos}: {ent[0]!r}')
    starts.append(i); pos = i + 1
assert starts[0] == 0, f'first chunk must start at the beginning ({starts[0]})'
ends = starts[1:] + [len(txt)]
scenes = []; prev = None; words_total = len(txt.split()); t = 0.0; TOTAL = 532.0
for k, (ent, a, b) in enumerate(zip(S, starts, ends)):
    vo = txt[a:b].strip(); tpl = ent[1]; nw = len(vo.split()); d = TOTAL * nw / words_total
    pose = [p for p in POSES if p != prev][k % (len(POSES) - 1)]; prev = pose
    scenes.append(dict(id=k + 1, start=round(t, 2), end=round(t + d, 2), duration=round(d, 2), timing='placeholder (word-count proportional)', voiceover=vo,
        headline=ent[2], red_italic_word=ent[3], tag=f'// {k+1:02d} · {ent[4]}', counter=ent[5] or dict(label='RUNTIME', clock=True), layout=TPL_LAYOUT[tpl], template=tpl, p=ent[6],
        graphic=dict(zones=LAY[TPL_LAYOUT[tpl]]), pose=pose, music_intensity=4, transition_out=dict(type='halftone-dot wipe', seconds=.4)))
    t += d
out = dict(meta=dict(frame=[1920, 1080], fps=30, total_seconds=round(t, 2), timing_source='placeholder', language='Hinglish', wipe_half=.2, wipe_variants=True, progress_bar=False,
    notes=['Source: script/8min_script.txt (verbatim). On-screen figures are from the script and NOT fact-checked.']), layouts=LAY, scenes=scenes)
(HERE / 'design/storyboard.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(len(scenes), 'scenes, avg', round(t / len(scenes), 2), 's/scene (placeholder)')
long_ = [(s['id'], s['duration'], len(s['voiceover'].split())) for s in scenes if len(s['voiceover'].split()) > 17]
print('long chunks (>17 words):', long_)
