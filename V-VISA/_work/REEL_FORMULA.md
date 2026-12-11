# V-Visa reel formula: "Day N of knowing study visa"

Read this before writing any script or building any video. It adapts the structure of the reference video (claim, authority, problem, one number, three steps, comment trigger) to study-abroad guidance for Indian students. The accuracy rules in section 7 always win over style.

---

## 1. Every reel in one line

One small, useful idea. A bold first line, a simple reason, three clear steps, one takeaway, a soft CTA. Total video 45-60 s: a 3 s opener plus 42-55 s of voice (about 110-145 words).

## 2. The seven beats

Word budgets assume about 130 words in total. Scale all beats together to fit the final voice length.

| # | Beat | Voice time | Words | Job |
| --- | --- | --- | --- | --- |
| 1 | **Hook** | 0-4 s | 8-12 | A bold, specific line that challenges a common belief. No greeting, no "hi guys". |
| 2 | **Ground** | 4-9 s | 15-20 | Why this matters or where the rule comes from. Point to official sources (embassy, immigration, university sites), not to invented people or statistics. |
| 3 | **Problem** | 9-20 s | 30-35 | What most students do wrong. Use 2 short, generic examples ("many students...", "a common mistake is..."). Never a made-up student story. |
| 4 | **One number** | 20-25 s | 10-15 | One memorable count that is structural, not a rule that changes: "3 questions", "5 documents", "12 months". Not fees, not funds thresholds, not quotas. |
| 5 | **Method** | 25-42 s | 35-45 | Three short steps, spoken as "First... Second... Third...". Each step has a one-line example. |
| 6 | **Payoff** | 42-48 s | 10-15 | The takeaway in one quotable line ("Don't just collect X. Collect Y."). |
| 7 | **CTA** | 48-55 s | 12-18 | Soft: "DM START or visit vvisa.in". Optionally one comment question for the first comment. |

Fit the length: if the voice lands under 45 s total, hold the payoff and CTA scenes longer. If over 60 s, cut one example from the problem beat. Never regenerate the voice just to change length.

## 3. Voice style

- Simple English with light Hinglish. Short sentences. Friendly senior speaking to a junior.
- Write "V Visa" in the voice text, "mitto X" for mittoX. Captions show V-Visa and mittoX normally.
- Speak numbers as words the voice reads well ("five", "twelve months").
- One idea per sentence. Repeat the key phrase twice across the reel (hook and payoff) so it sticks.

## 4. Caption style (on screen, top of frame)

- Large, centered, near the top. Words appear a few at a time, synced to the word timestamps.
- Keywords turn gold: the one noun or number per line that carries the meaning.
- Two lines at most on screen. Never cover the logo (top-left) or avatar (bottom-right).
- Scene changes every 2-4 s. Each scene has one illustrated prop in the middle of the frame.

## 5. Visual system

| Element | Rule |
| --- | --- |
| Canvas | 1080x1920, 30 fps. |
| Opener | 3 s. "DAY 0N" large, then "of knowing study visa". |
| Logo | v-visa badge top-left on every frame. |
| Avatar | One sticker from `Avatars_clean/` bottom-right, chosen to match the emotion of the line (headache for the problem, thumbs for the fix, think for a question). Raw, no white border. |
| Progress | A small 3-step bar during the Method beat (STEP 1, STEP 2, STEP 3) or a ladder that fills as the reel moves on. |
| Contrast | Alternate dark and light scenes: dark for the claim and problem, light for the examples and steps. |
| Theme | A new colour world and prop set every day. Check the playbook so it differs from earlier days. |
| Motion | Elastic slide-ins, pop-ups, wipe transitions. Fade everything to the brand-blue CTA scene in the last 3 s. |
| Audio | Royalty-free synthesized music under the voice (ducked), SFX on scene changes, about -14 LUFS. |

### Prop library (draw as illustrations, no real brand logos)

Passport and stamp, offer letter, bank statement card, checklist with ticks, folder with tabs, calendar and intake timeline, globe with pins, safe dial (for funds), balance scale (compare two options), interview desk with spotlight, university building, suitcase and boarding pass, phone chat bubble, red "REJECTED" and green "APPROVED-STYLE" stamps (use only as story props, never as a promise), timer ring, job-board style pinboard, filing cabinet, stage curtain.

## 6. Topic and country rotation

- Rotate countries: UK, USA, Canada, Australia, Germany, Ireland, New Zealand.
- Rotate themes: eligibility basics, documents checklist, financial proof, SOP/LOR tips, IELTS/PTE/TOEFL, intake timelines, scholarships, interview prep, common rejection reasons, myths vs facts, post-study work, country comparisons, student-life budgeting.
- Take the next unchecked topic in the playbook calendar. Never repeat a topic already used.
- If a country or topic needs a fact you are not sure is current, choose a different topic.

## 7. Accuracy and compliance (override everything above)

- Evergreen, widely stable facts only.
- No exact fees, funds thresholds, quotas or policy dates. If a number matters, say "check the official website for current numbers".
- Never promise or imply visa approval, scholarships or jobs. No "100% success" and no "guaranteed".
- No fake testimonials, invented statistics or invented student stories.
- Do not name or disparage competitors. No copyrighted music, characters or brand logos.
- Do not quote or name real people or firms as authorities unless the claim is certain and widely documented. Prefer "official immigration websites" and "universities".
- Every caption ends with: "General guidance only. Rules change, so confirm with official sources or talk to our counsellors."
- If a script fails any rule above, rewrite it. If it cannot be fixed, pick a different topic.

## 8. Output files for each day

| File | Content |
| --- | --- |
| `Script/dayNN.json` | day, date, country_focus, theme, topic, hook_text, script (time, voiceover, on_screen_text, visual), voiceover_full, music_mood, caption, hashtags (max 8), cta, alt_text, cover_text, confidence_check. |
| `Script/dayNN.md` | Voiceover, caption, first comment, theme line. |
| `Existing_Video/study-visa-dayNN.mp4` | Final reel. |
| `Existing_Video/study-visa-dayNN_caption.txt` | Caption and first comment. |

## 9. Script template (fill in)

```
HOOK (0-4 s):    [Bold line that challenges a common belief]
GROUND (4-9 s):  [Why it matters; points to official sources]
PROBLEM (9-20 s):[What most students get wrong; two generic examples]
NUMBER (20-25 s):["N things" that frames the method]
METHOD (25-42 s):[First... Second... Third...]
PAYOFF (42-48 s):["Don't just X. Do Y."]
CTA (48-55 s):   [Soft CTA: DM START or visit V Visa dot in]
```

## 10. Worked example: Day 5, proof of funds (draft, for style only)

**Topic:** Proof of funds explained simply. **Country focus:** general. **Theme:** financial proof.

**Voiceover (about 135 words):**

Having money in the bank isn't the same as proving it.

Visa officers don't only look at how much you have. They look at where it came from, and whether it's really available to you.

Many students collect a big balance at the last minute and hope it's enough. Others send documents that don't match each other. Both create doubts that did not need to exist.

So remember three questions. First, whose money is it? Parents, a loan, a scholarship, or your own savings. Say it clearly and keep the papers that show it. Second, where did it come from? Sudden large deposits with no paper trail raise questions, so keep records. Third, can you show it clearly? Matching names, clean statements, documents that tell one simple story.

The exact amount depends on your country and changes over time, so always check the official website for current numbers.

Don't just collect money. Collect clarity.

Want your documents in order? DM START or visit V Visa dot in.

**On-screen caption keywords (gold):** "proving it", "where it came from", "three questions", "clarity".

**Scene plan (adapt theme and props):**

| Time | Scene | Prop |
| --- | --- | --- |
| 0-3 s | Opener: "DAY 05 of knowing study visa" | Title card |
| 3-7 | Hook | Piggy-bank-style jar with a question mark |
| 7-12 | Ground | Official-style document with a magnifier |
| 12-23 | Problem | Two bank statements that do not match; a sudden-deposit bar chart |
| 23-28 | Number | Safe dial stopping on "3" |
| 28-44 | Method | Three cards: "Whose money?", "Where from?", "Show it clearly" with a STEP 1/2/3 bar |
| 44-50 | Payoff | Balance scale: "money" vs "clarity", clarity wins |
| 50-58 | CTA | Brand-blue closing card: DM START, vvisa.in |

**Caption:**

Day 5 of knowing study visa. Proof of funds is not just a big number. It is a clear story: whose money, where it came from, and whether you can show it. Save this and send it to a friend who is preparing documents. DM START to talk to a counsellor.

General guidance only. Rules change, so confirm with official sources or talk to our counsellors.

**Hashtags (max 8):** #studyabroad #studyvisa #indianstudents #proofoffunds #visatips #studyoverseas #vvisa #mittoX

**First comment:** Which document confuses you most? Comment below and we will cover it. DM "START" or visit vvisa.in.

**confidence_check:** Describes a general principle (officers look at source and availability of funds) without any amount, date or country-specific rule, and points to official websites for current figures.

## 11. Pre-publish checklist (the daily task runs this itself)

- [ ] Day number is last logged day + 1.
- [ ] Topic is new and from the calendar, or clearly different from earlier ones.
- [ ] Voice is 42-55 s, final video 45-60 s.
- [ ] No exact fees, thresholds, quotas or dates. No promises, no invented stories or statistics, no competitor names.
- [ ] Caption ends with the disclaimer.
- [ ] Logo top-left, avatar bottom-right, captions in sync, nothing cut off.
- [ ] Theme and props differ from earlier days.
- [ ] CTA shows DM START and vvisa.in.
- [ ] Loudness about -14 LUFS, 1080x1920, 30 fps.
- [ ] The real voiceover is on the video. No voice means no post.
