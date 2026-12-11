# Motion, effects and animation library (from reference video 2, "product demo" style)

Source: a 40 s, 720x1280, 30 fps vertical reel (a software-product promo, not about visas). Reviewed at 2 frames per second plus close-ups of the transitions. This file records HOW it looks and moves so the daily V-Visa builder can reuse the techniques. It sits beside `VISUAL_LIBRARY.md` (reference video 1: props and scenes). Use both. Use this one for motion, transitions, captions and UI-card effects.

**Do not copy:** the product, its name, the Claude or Instagram logos, the "2M views" claims, the "RIP" comment trigger or any wording. Take the techniques only. Every number on a V-Visa reel stays illustrative and labelled so. The accuracy rules in `REEL_FORMULA.md` always win.

---

## 1. What the video is (one paragraph)

A fast "screen-demo explainer". Every 2-3 seconds a new product-UI mockup (cards, lists, dials, a phone) slides in under a big kinetic headline. The headline is split into 1-3 line chunks that follow the voice word by word. One keyword per chunk is flashed huge in blue before it settles into the line. The background flips between a dark pixel-grid world and a light pixel-grid world, joined by a pixel-block dissolve. A tiny brand pill sits at top-centre the whole time. It ends on a profile card and a comment trigger.

## 2. Structure and timeline (40 s, 17 scenes)

| # | Time | World | Caption chunk (paraphrase) | Hero visual | Signature effect |
|---|---|---|---|---|---|
| 1 | 0-3 | Light | "This brand new [plugin] lets you run your [account] on autopilot" | Connector card pair (app card + dark tile) with a plugin badge, then a 6-card post queue | Words pop in; the "brand new" word is flashed huge; status pills flip waiting to connected; toggle flips OFF to ON |
| 2 | 3-5.5 | Light | One word per beat: "Research. Scripts. Editing. Posting." | Left menu list with a blue highlight bar and cursor that steps down; a 4-stage pipeline strip below fills left to right | Highlight bar slides to the next row each 0.5 s; matching stage card in the strip gets ticks |
| 3 | 5.5-8.5 | Dark (pixel-wipe in) | "And it got over 2M views in the last 2 weeks." | Stat card, big number, 14-bar chart with a rising line | Number counts up 0 to 2M; bars grow in sequence; line draws left to right; "2 weeks" pill drops in |
| 4 | 8.5-9.5 | Light | "But that's not even the craziest part." | Locked "sealed" card with a padlock, a small "coming next" card | Card un-seals with pixel dissolve at the edge |
| 5 | 9.5-11.5 | Dark | "Most people use AI for video editing, but the" | Editor window with a checklist, a waveform timeline and 5 avatar chips below | Checklist ticks one by one; playhead sweeps; avatars light up |
| 6 | 11.5-13 | Light | "hard part was never making the video." | A balance board: "VIDEO" on one side, "IDEAS" with a "?" box on the other, a load dial | Beam tilts; dial needle swings; "?" box wobbles |
| 7 | 13-15.5 | Dark | "This tool lets you find video ideas, watch the top account," | List of 8 reel cards in a "scanning" panel, checkmarks land on the best ones, then one profile card pops out | Rows dim except the picked ones; scan line moves down; checks pop |
| 8 | 15.5-19.5 | Light | "repurpose ideas into your video styles, words, and target audience." | Three layered cards: style chips, a script box that types itself, audience cards that get picked | Typewriter text with caret; chips tick; cursor clicks an audience card and sparkles fly out |
| 9 | 19.5-22 | Dark | "And it all lives in one dashboard" | Two-column board: Ready to Post / Posted | Cards slide between columns; the badge "1" flashed huge as "one" |
| 10 | 22-25 | Light | "that runs on your own [account], which means no platform token limits, expensive API credits." | A meter bar going red to a "limit reached" lock, then blue with an infinity sign; a receipt card with a big red X stamp; ends on a check card | Meter jumps red then bursts into pixel particles and refills blue; X stamp slams on the receipt |
| 11 | 25-29 | Dark | "You can even control the mobile app, track your account and it learns from your best videos." | Phone mockup, a finger taps a button, a line chart panel, then a ranked list 01 02 03 and a "next script" card | Finger tap with ripple; phone slides left to make room; list rows reorder |
| 12 | 29-31 | Light | "Even if you never show your face," | Camera viewfinder with corner brackets, a face outline, "Show face: OFF" toggle | Toggle flips; a "Faceless - ready" chip fades in |
| 13 | 31-34 | Dark | "It created these videos in seconds, which got me over 2 million views in 2 weeks." | Grid of 7 finished vertical thumbnails, then one big 2,000,000 card rises over them | Thumbnails stagger-pop; the number card scales up with glow |
| 14 | 34-38 | Dark | "And you can even try it for completely free with unlimited platform usage for 7 days." | "FREE TRIAL Day n of 7" card with 7 tick boxes, phone onboarding checklist, usage meter | Ticks fill one per half second; the 7th is a bigger number; infinity sign |
| 15 | 38-40 | Light | "Comment "RIP" and I'll send you the tool." | Brand tile, profile card (3 posts, followers, Follow button) | Follow flips to Following; follower count ticks up by one; logo pixelates in |

(Scenes 2, 4, 6, 12, 15 are the "light" beats. Everything else alternates, so a light scene never lasts more than 4 s and a dark scene never more than 4 s.)

## 3. Constants (never change)

- **Brand pill** top-centre: a tiny grid icon + wordmark, 14-16 px of cap height at 720 wide. For V-Visa: the v-visa logo badge stays top-left (series rule), but a small "Day N of knowing study visa" pill could sit top-centre as a secondary tag.
- **Headline** is always in the top third, centred, 2-3 lines, heavy tight sans-serif (like Inter Tight / Plus Jakarta 800). Colour: near-black on light, white on dark. Keyword: blue gradient. For V-Visa swap the blue for the gold keyword colour (gold gradient on dark, deep navy-to-blue on light) and keep one "hero word" per chunk.
- **UI cards** are rounded (16-24 px), white on light, charcoal on dark, soft shadow, 1-2 px outline. The active item has a 2 px blue outline plus a faint blue glow.
- **Micro-labels** are tiny UPPERCASE mono text (e.g. "SEALED - NEXT FEATURE", "VIEWS A DAY"). Use them to name things and make the mockups feel real.
- **Background**: a faint pixel-grid of slightly different squares; on dark scenes some squares glow blue. This is what makes the pixel-dissolve transition feel native.
- **Cursor**: a classic arrow cursor that glides to a target, clicks with a ring ripple, then the UI responds 100 ms later.

## 4. Caption (headline) mechanics

1. Chunks of 3-8 words, 1-3 lines, replaced (not scrolled) at each new thought. A chunk lives 1.5-3.5 s.
2. Words appear in time with the voice. Each word: opacity 0 to 1, y +14 px to 0, 6-8 frames, ease-out.
3. **Hero-word flash** (1 per chunk, about 0.4 s): the keyword appears alone at about 2.2x size in blue gradient, slightly motion-blurred, centred where the line will be. In the next 8 frames it shrinks and slides into its place in the sentence while the other words fade in around it. Seen on: "Claude", "2M", "craziest", "find", "repurpose", "one", "no", "mobile", "never", "videos", "free", "RIP".
4. Optional underlay: a ghost of the previous chunk fades out at 20 % opacity behind the new hero word (a cross-fade overlap).
5. Small inline icons may precede a keyword (a plug before "plugin", a robot before "AI", a clapperboard before "videos", a phone before "mobile"). Keep them 1 em tall and drawn in the same blue.
6. Quote marks and brand words are set in the blue colour too ("RIP").

## 5. Transition catalogue

| Name | Where used | Recipe |
|---|---|---|
| **Pixel-block wipe (dark to light, light to dark)** | Scene 2 to 3, 8 to 9, 12 to 13 | Draw the incoming world as a grid of 24-48 px squares. Each square appears at a random time inside a 0.4 s window (random per square, biased left to right or top to bottom). Edge squares are 1-2 shades off so the edge shimmers. Blue glowing squares drift at the front. |
| **Pixel dissolve of an object** | Locked card, token meter, logo reveal | Split an element into small squares, scatter each by 10-40 px with a random 0-0.3 s delay, fade to 0. Reverse it to assemble. |
| **Slide-and-fade stack** | Scenes 1, 7, 9 | New card enters from below (y +60 px, scale 0.96) with an elastic-out ease, 0.35 s, while the old one moves up 30 px and dims to 40 %. |
| **Hard cut with scale-up** | Scene 13 hero number | Number card scales from 0.8 to 1.0 with glow while thumbnails behind it blur and dim. |
| **Camera nudge** | Scene 11 | The phone mockup slides 120 px left while a second panel slides in from the right, 0.5 s, ease-in-out. |

Rule: one transition style per day as the main one, a second as a spice. Do not use more than two styles in a reel.

## 6. UI-effect recipes (reuse as building blocks)

Timings are for 30 fps. "e-out" = cubic-bezier(.2,.8,.2,1). "elastic" = overshoot 8 %.

| Effect | Recipe |
|---|---|
| Count-up number | 0 to target in 0.9-1.2 s, ease-out. Use tabular numerals so the width does not jitter. Add a slight glow at the end. |
| Bar chart grow | 14 bars, each scales Y from 0 with 40 ms stagger. A line draws on top (stroke-dashoffset), the last dot pulses. |
| Meter bar fill | Bar fills in 0.6 s. If it hits the limit: turn red, shake 6 px for 0.2 s, show a "LIMIT" tag, then burst into pixels and re-fill in blue with an infinity sign (this shows the opposite state). |
| Highlight bar list | A rounded outline rectangle slides from row to row (0.2 s, e-out). The text of the active row turns dark; others stay grey. |
| Tick-off checklist | Empty circle to filled blue circle with a white tick; 0.15 s pop (scale 0.6 to 1.1 to 1). One per 0.4-0.5 s. |
| Toggle flip | Knob slides 0.18 s, track colour grey to blue (ON) or blue to grey (OFF). Label swaps at the midpoint. |
| Typewriter with caret | 3 characters per frame group; a blinking caret; a soft cursor-trail highlight on the last word. |
| Cursor click | Cursor eases to target (0.4 s, slight arc). At arrival the cursor scales to 0.9, a ring expands from 0 to 40 px and fades, then the target responds. |
| Finger tap (mobile) | A flat 3D finger comes from bottom, taps, a ripple circle plays under the fingertip, the button state changes. |
| Stamp slam | A red outlined X or "REJECTED" scales from 2.4 to 1.0 with rotation -8 deg to -4 deg in 0.12 s, then a 3 px screen shake. Use only as a story prop, never as a promise. |
| Padlock unseal | Locked card with a padlock icon; the lock pops, the blurred text beneath sharpens, a pixel dissolve eats the seal from the edges. |
| Balance beam | Beam rotates around a centre pivot with an elastic ease; a dial needle swings to a value; a "?" box wobbles. |
| Scan list | A thin blue scan line moves down 8 rows (1 s). Rows not selected dim to 35 %; selected rows get a blue check and a faint glow. |
| Card reveal "pop" | Scale 0.92 to 1.0, opacity 0 to 1, y +20 to 0, 0.3 s, e-out, stagger 60 ms between siblings. |
| Sparkle burst | 6-10 tiny blue squares fly 20-60 px from the click point and fade in 0.4 s. |
| Profile follow | "Follow" button squashes, flips to "Following", counter ticks +1, small confetti squares. |
| Rolling highlight on a number | The digit that changes briefly turns blue and rises 4 px. |

## 7. Light and dark worlds

| | Light | Dark |
|---|---|---|
| Base | #F4F6FB with a faint 1 px grid and a few pale squares | #22252C with darker/lighter squares and a few glowing blue squares |
| Cards | White, blue-tinted shadow | #2B2F38 with a subtle top border highlight |
| Headline | #111827 | #FFFFFF |
| Keyword | Blue gradient (#1E40FF to #5B8CFF) | Same blue, brighter, soft outer glow |
| Use for | Explanations, steps, examples, the opener, the CTA | Proof, numbers, dashboards, "wow" beats |

V-Visa mapping: dark = navy #0B1B3A with gold keywords (as in the earlier days); light = warm off-white with navy and gold. Change at least one of: grid style (dots, lines, squares), corner radius, shadow colour so the days do not look identical.

## 8. Rhythm and pacing rules extracted

- A new visual or a clear change every 1.5-3 s. Never more than 3.5 s with no motion.
- One headline chunk per thought, and each chunk has exactly one hero word.
- Within a scene, the hero object appears first (0-0.3 s), supporting objects follow (stagger 60-120 ms), the cursor or finger acts at 40-60 % of the scene, the result state appears at 70-80 %.
- Numbers always move (count, tick, draw) rather than appear.
- Dark and light worlds alternate roughly every 3 s; each change uses the pixel wipe.
- The last 2 s is a calm, light, card-based CTA: a profile-like card with a button that changes state.
- No music is visible, but the cuts line up with beats: scene changes land on whole-second boundaries in many places (3.0, 5.5, 8.5, 9.5, 11.5, 13.0, 15.5, 19.5, 22.0, 25.0, 29.0, 31.0, 34.0, 38.0).

## 9. Study-visa adaptations (ready-to-use ideas)

Each idea reuses a recipe above with study-abroad content. All figures are illustrative and labelled.

| Reel topic | Reused effect | Visual idea |
|---|---|---|
| Documents checklist | Tick-off checklist + highlight bar list | A "Document pack" card; items tick one by one; a progress ring fills; a final "ready" chip |
| Proof of funds | Locked card unseal + balance beam | A sealed "Funds" card unseals; a beam with "Money" vs "Clarity" tilts to clarity |
| Intake timeline | Pipeline strip + count-up | A 6-stage strip (Research, Shortlist, Apply, Offer, Visa, Fly) fills left to right with a day counter |
| SOP/LOR | Typewriter with caret | An SOP draft types itself; weak lines get a soft underline; a strong opening line gets a gold glow |
| IELTS/PTE | Meter bar + dial | Four skill meters fill; a needle swings; a "target" band lights |
| Interview prep | Scan list + cursor click | A list of 6 questions; the cursor picks 3; a spotlight desk appears |
| Rejection reasons | Stamp slam (story prop) | A pile of papers; a red "Mismatch" stamp lands on two of them; then a clean pack gets a green tick (no approval promise) |
| Myth vs fact | Toggle flip | A "Myth / Fact" toggle flips on each card; the wrong card dims |
| Country comparison | Balance beam + two-column board | Two country cards slide in; labelled rows tick; no ranking claims |
| Budgeting | Bar chart grow + meter | A monthly bar chart with category chips; a meter shows "plan vs spend" (illustrative) |
| CTA | Profile follow card | A V-Visa profile card; Follow flips to Following; "DM START" chip pulses; vvisa.in below |

## 10. Daily improvisation (extends the VISUAL_LIBRARY.md rules)

Each day pick ONE item from every row so the reel feels new:

| Slot | Options |
|---|---|
| Main transition | Pixel-block wipe / slide-and-fade stack / camera nudge / curtain / page-turn |
| Hero-word flash | Gold gradient scale-in / slice reveal (mask wipe) / letters rain from top / glitch flicker (0.2 s) |
| Hero UI object | Dashboard card / phone mock / document pile / dial / calendar strip / chat thread |
| Cursor action | Click ripple / finger tap / drag-and-drop card / swipe |
| Grid style | Squares / dots / diagonal lines / graph paper |
| Number effect | Count-up / odometer roll / tick stamp / progress ring |
| Closing card | Profile card / boarding pass / chat reply / offer-letter-style card (a story prop, never real) |

Keep constant: logo top-left, avatar bottom-right, caption position, accuracy rules, CTA text.

## 11. Build notes (HTML + `seek(t)` pipeline)

- Implement every effect as a pure function of time `t` (no CSS animations running on their own). Compute eased values with small helpers: `ease.out(x)`, `ease.elastic(x)`, `lerp(a,b,k)`, `clamp01(x)`.
- Pixel wipe: use a fixed seeded random table of delays per cell so frames are deterministic. Draw it on a canvas overlay with `fillRect` per cell (48 x 27 cells for 1080 x 1920 at 40 px).
- Hero-word flash: render the word twice (huge copy, normal copy). Cross-fade between them while interpolating position and scale between 8 frames.
- Typewriter: slice the string by `floor(progress * length)`; caret blinks at 2 Hz.
- Keep each scene's DOM tiny. Reuse card components (card, chip, meter, checklist, toggle, cursor) across scenes so a new day only changes content, not code.
- Check three full-size frames per scene boundary for overlap and cut-off text before the full render.

## 12. Compliance checklist for these visuals

- No real brand logos (no Claude, Instagram, WhatsApp, embassy crests, airline marks). Draw generic icons.
- Any number on a card is labelled "Illustrative example".
- No screenshots of real people or real documents. Avatars come only from `Avatars_clean/`.
- Stamps and approval-style graphics are story props only; never imply an outcome for the viewer.
- Do not reuse the reference's claims ("2M views", "free for 7 days", "unlimited") or its comment trigger.
