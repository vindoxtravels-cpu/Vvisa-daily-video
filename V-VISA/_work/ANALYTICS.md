# ANALYTICS.md - reel performance log and improvement rules

Living file. The daily task reads it before writing a script, updates the tables from Metricool, and applies the "Active adjustments" in section 5. Edit section 5 by hand any time and the next run will follow it.

Brand: virtualvisa_ai, Metricool blogId **7869676**, timezone Asia/Calcutta, network Instagram (Reels).

---

## 1. When to measure

| Check | When | Why |
| --- | --- | --- |
| 24 h | The morning after posting (the 9:08 AM run) | First read: reach, views, likes, comments |
| 72 h | 3 days after posting | Most of the reach has landed |
| 7 d | A week after posting | Final numbers used for decisions |

Each daily run reviews every reel that has just crossed 24 h, 72 h or 7 d and fills the matching columns. Never invent a number. If Metricool returns nothing for a reel, write `n/a` and the reason.

## 2. How to pull the data (Metricool connector)

1. `getBrandSettings` is not needed again. Use blogId 7869676 as `brandId`.
2. Per-reel metrics: `getAnalyticsDataByMetrics` with `brandId` 7869676, `from` = the day before posting 00:00+05:30, `to` = now, and these fields (Instagram Reels connector):

| What we want | fieldId |
| --- | --- |
| Reel date and time | IGRE02 |
| Caption text (to identify the day) | IGRE03 |
| Reel URL | IGRE06 |
| Views | IGRE23 |
| Reach | IGRE11 |
| Likes | IGRE10 |
| Comments | IGRE07 |
| Shares | IGRE21 |
| Saves | IGRE12 |
| Reposts | IGRE29 |
| Interactions (likes + comments + saves + shares) | IGRE09 |
| Engagement (interactions per 1000 reached) | IGRE08 |
| Average watch time | IGRE24 |
| Retention (average % watched) | IGRE27 |
| 3-second view rate | IGRE28 |
| Video duration | IGRE26 |

Do not use the fields Metricool marks as deprecated (IGRE13, IGRE15).

3. Account level (once a day): Instagram Evolution fields: followers IGEV01, followers gained IGEV43, followers lost IGEV44, reels views IGEV23, reels reach IGEV26, accounts engaged IGEV42. Range: the last 7 days.
4. Match each row to a day by the caption text ("Day N of knowing study visa") or the posting time.
5. Posting status check: `getScheduledPosts` shows only unpublished posts. If a reel is missing from analytics and also not scheduled, record "not published" and send a push notification.

## 3. DMs and the "DM START" trigger

Metricool does not report direct messages. So:
- Try the Upload_Post connector: `list_dm_conversations` (and `get_autodm_logs`) for the Instagram profile, if Instagram is connected there. Count conversations started since the reel went live whose first message contains "START" (any case). Record the count and the method.
- If that connector has no Instagram profile or returns nothing, write `DM START: not measurable automatically` and leave the cell for manual entry. Do not guess.
- The first-comment question is a second signal. Record the comment count; if Metricool exposes comment text, note recurring questions in "Learnings".

## 4. Results log

### 4a. Per reel (one row per day; the task fills the columns it can)

| Day | Date posted | Topic | Country | Theme | Hook (first line) | Length (s) | Views 24h | Views 72h | Views 7d | Reach 7d | Likes | Comments | Shares | Saves | Avg watch (s) | Retention % | 3s view rate % | DM START | New followers (day) | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 2026-11-05 10:17 (posted) | Proof of funds | General | Financial proof | Money in the bank is one thing, proving it is another | 59.1 | | | | | | | | | | | | | | pending |

Pulled 2026-11-10 (Metricool, Instagram Reels; columns are views, reach, likes, comments, shares, saves, avg watch s, 3s rate, interactions): Day 3 (11-04): 147 views, 117 reach, 7 likes, 1 comment, 1 share, 1 save, 7.7 s, 18.7. Day 4 (11-05 06:32): 161 views, 131 reach, 8 likes, 1 comment, 15 shares, 1 save, 4.5 s, 11.0, 25 interactions. Day 5 (11-05 10:17): 121 views, 107 reach, 1 like, 1 comment, 0 shares, 2 saves, 5.4 s, 15.5. Day 6 (11-09 07:56, 24h): 108 views, 100 reach, 1 like, 1 comment, 0 shares, 0 saves, 2.3 s, 3.0. Retention % (IGRE27) returned null for all. DM START: not measurable automatically (not checked via Upload_Post this run). Account-level Evolution fields not pulled this run.

Verdict values: `Strong`, `Average`, `Weak`, `Too early`. Use `Too early` until the 72 h check is in.

| 7 | 2026-11-10 (NOT scheduled, hosting failed) | IELTS vs PTE vs TOEFL | General | Language tests | IELTS, PTE or TOEFL? There is no single winner. | 59.5 | | | | | | | | | | | | | | | pending |

Pulled 2026-11-11 (Metricool, Instagram Reels): Day 7 (11-10 06:32, 24h): 117 views, 98 reach, 0 likes, 1 comment, 0 shares, 0 saves, 3.7 s avg watch, 9.3 3s rate. Day 6 (11-09 07:56, 72h): 112 views, 100 reach, 1 like, 1 comment, 0 shares, 0 saves, 3.6 s, 4.9. Day 5 (7d window nearly): 122 views, 107 reach, 1 like, 1 comment, 0 shares, 2 saves, 5.4 s, 15.3. Day 4 (11-05 06:32): 162 views, 131 reach, 8 likes, 1 comment, 15 shares, 1 save, 4.5 s, 10.9. Day 3: 149 views, 117 reach, 7 likes, 1 comment, 1 share, 1 save, 7.7 s, 18.5. Retention % null for all. DM START: not measurable automatically (Upload_Post not queried). Account-level fields not pulled this run.

| 8 | 2026-11-11 (NOT scheduled, hosting failed) | Germany study visa basics | Germany | Forest/sand/copper, paper docs + travel | Got a German admission letter? That's not your visa yet. | 59.1 | | | | | | | | | | | | | | | pending |

| 9 | 2026-11-12 12:00 IST (scheduled, Metricool 425265150) | Canada study permit basics | Canada | Aurora/snow, UI cards + forms | Got a Canadian offer letter? That is not your study permit yet. | 55.1 | | | | | | | | | | | | | | | pending |

Pulled 2026-11-12 (Metricool, Instagram Reels; views, reach, likes, comments, shares, saves, avg watch s, 3s rate, interactions): Day 8 (11-11 07:05, posted manually, ~27 h): 142 views, 116 reach, 6 likes, 1 comment, 11 shares, 0 saves, 7.4 s, 29.4, 18 interactions. Day 7 (11-10 06:32, 72 h): 118 views, 99 reach, 0 likes, 1 comment, 0 shares, 0 saves, 4.1 s, 9.2. Day 6 (11-09 07:56): 112 views, 100 reach, 1 like, 1 comment, 0 shares, 0 saves, 3.6 s, 4.9. Day 5 (11-05 10:17): 122 views, 107 reach, 1 like, 1 comment, 0 shares, 2 saves, 5.4 s, 15.3. Day 4 (11-05 06:32): 165 views, 132 reach, 8 likes, 1 comment, 15 shares, 1 save, 4.6 s, 11.4. Day 3: 149 views, 117 reach, 7 likes, 1 comment, 1 share, 1 save, 7.7 s, 18.5. Retention % and account-level Evolution fields not pulled this run; DM START not measurable automatically (Upload_Post DMs not queried).

| 10 | 2026-11-16 12:00 IST (scheduled, Metricool 429598293) | UK student visa basics | UK | Burgundy/cream/brass, tickets + paper UI | Got a UK offer letter? That's not your student visa yet. | 57.9 | | | | | | | | | | | | | | | pending |

Pulled 2026-11-16 (Metricool, Instagram Reels; views, reach, likes, comments, shares, saves, avg watch s, 3s rate, interactions): Day 9 (11-12 06:32, ~4 d): 101 views, 95 reach, 0 likes, 1 comment, 0 shares, 0 saves, 4.2 s, 14.6, 1 interaction. Day 8 (11-11 07:05): 149 views, 119 reach, 6 likes, 1 comment, 11 shares, 0 saves, 7.3 s, 28.0, 18 interactions. Day 7 (11-10): 118 views, 99 reach, 0 likes, 1 comment, 0 shares, 0 saves, 4.1 s, 9.2. Day 6 (11-09): 112 views, 100 reach, 1 like, 1 comment, 0 shares, 0 saves, 3.6 s, 4.9. Retention % (IGRE27) not requested/null. Account level (Instagram Evolution, 11-09..11-16): followers 3-5 at the daily reads (IGEV01), reels views 109-257 per day where reported (11-12 peak 257 includes an unrelated street-interview reel posted 11-12 13:13: 156 views, 44.4 3s rate). DM START: not measurable automatically (Upload_Post DMs not queried). No reel was published 11-13..11-15.

| 19 | not posted (script only, 2026-12-03) | 5 study visa myths busted | General | Myths vs facts | Heard a study visa tip from a friend? It could be a myth. | n/a (not built) | | | | | | | | | | | | | pending |

| 20 | not posted (script only, 2026-12-04) | Biometrics and medicals explained | General | Eligibility basics and documents | Your biometrics and your medical test are not the same thing. | n/a (not built) | | | | | | | | | | | | | pending |
| 21 | not posted (script only, 2026-12-05) | Budgeting your cost of living abroad | General | Student-life budgeting | Your tuition fee is not your full study abroad budget. | n/a (not built) |  |  |  |  |  |  |  |  |  |  |  |  |  | pending |

Pulled 2026-12-08 ~05:00 UTC. SOURCE IS NOT METRICOOL (sign-in refused): Instagram's own insights via the Composio Instagram connection (virtualvisa_ai). Values are lifetime totals at pull time, so they are not the 24h/72h/7d columns above. "Skip %" is Instagram's reels skip rate, not Metricool's 3 s view rate. Retention % and DM START: n/a (not returned / not measurable automatically). New followers per day: n/a. Verdict uses views and average watch time (proxy for retention) against the Days 11-18 medians (128.5 views, 5.9 s).

| Day | Posted | Topic | Views | Reach | Likes | Comments | Shares | Saves | Avg watch s | Skip % | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 | 11-26 | Australia basics | 110 | 100 | 1 | 0 | 0 | 1 | 3.6 | 82.2 | Weak |
| 12 | 11-27 | USA F-1 basics | 127 | 108 | 0 | 0 | 0 | 1 | 3.7 | 85.8 | Weak |
| 13 | 11-30 | Ireland basics | 125 | 102 | 1 | 0 | 0 | 0 | 4.9 | 72.5 | Weak |
| 14 | 12-01 | Scholarships vs loans | 122 | 105 | 0 | 0 | 0 | 0 | 6.9 | 75.9 | Average |
| 15 | 12-02 | Part-time work | 130 | 116 | 1 | 0 | 0 | 0 | 6.6 | 66.1 | Strong (barely) |
| 16 | 12-03 | Post-study work | 181 | 161 | 2 | 0 | 1 | 0 | 8.0 | 61.8 | Strong |
| 17 | 12-04 | 12-month timeline | 256 | 225 | 6 | 1 | 2 | 4 | 5.2 | 65.3 | Average |
| 18 | 12-05 | Document checklist | 1254 | 1103 | 14 | 0 | 15 | 26 | 10.4 | 62.0 | Strong |
| 19 | 12-07 | 5 myths busted (~24 h) | 130 | 105 | 3 | 1 | 0 | 0 | 8.7 | 73.9 | Too early |

Days 20, 21 and 22 were not on the account at pull time.

| 23 | not posted (script only, 2026-12-08) | Spotting visa scams and fake agents | General | Scams and fake agents | Someone promising you a guaranteed visa? That is your first warning sign. | n/a (not built) | | | | | | | | | | | | | pending |

Pulled 2026-12-10 ~04:53 UTC. SOURCE IS NOT METRICOOL (sign-in refused): Instagram insights via the Composio Instagram connection (virtualvisa_ai). Lifetime totals at pull time, not the 24h/72h/7d columns. Skip % is Instagram's reels skip rate. Retention % and DM START: n/a (not returned / not measurable automatically). Followers: n/a (not returned).

| Day | Posted (UTC) | Topic | Views | Reach | Likes | Comments | Shares | Saves | Avg watch s | Skip % | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 18 | 12-05 | Document checklist | 1358 | 1171 | 14 | 0 | 16 | 27 | 10.4 | 61.5 | Strong |
| 19 | 12-07 04:53 | 5 myths busted | 258 | 222 | 3 | 1 | 1 | 0 | 10.1 | 62.4 | Strong |
| 20 | 12-08 05:20 | Biometrics and medicals | 427 | 359 | 8 | 1 | 0 | 2 | 7.1 | 61.2 | Too early |
| 21 | 12-09 10:41 (~18 h) | Budgeting cost of living | 257 | 231 | 2 | 1 | 0 | 1 | 4.3 | 74.5 | Too early |
| 25 | not posted (script only, 12-10) | Arrival-week checklist | | | | | | | | | pending |

Days 22, 23 and 24 were not on the account at pull time. Account level 12-03 to 12-10 (all content): reach 22651, views 29860, accounts engaged 1920, mostly from one non-series Germany reel (12-08: 25031 views, 560 likes, 86 comments, 686 shares, 852 saves, 42.0 s avg watch, 50.2% skip).

Pulled 2026-12-11 ~06:17 UTC. SOURCE IS NOT METRICOOL (sign-in refused): Instagram insights via the Composio Instagram connection (virtualvisa_ai). Lifetime totals at pull time, not the 24h/72h/7d columns. Skip % is Instagram's reels skip rate. Retention % and DM START: n/a (not returned / not measurable automatically). Followers: n/a (not pulled).

| Day | Posted (UTC) | Topic | Views | Reach | Likes | Comments | Shares | Saves | Avg watch s | Skip % | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 20 | 12-08 05:20 (~3 d) | Biometrics and medicals | 430 | 362 | 8 | 1 | 0 | 2 | 7.0 | 61.8 | Average |
| 21 | 12-09 10:41 | Budgeting cost of living | 282 | 255 | 3 | 1 | 0 | 1 | 4.0 | 76.4 | Weak (views above, watch below the Days 11-18 median) |
| 22 | 12-10 04:54 (~25 h) | University: rankings vs fit | 140 | 123 | 3 | 1 | 0 | 0 | 5.6 | 78.6 | Too early |
| 23 | 12-11 05:11 (~1 h) | Visa scams and fake agents | 131 | 95 | 1 | 1 | 1 | 0 | 5.0 | 56.2 | Too early |
| 26 | not posted (script only, 12-11) | Student health insurance basics | | | | | | | | | pending |

Per-reel row for Day 26: date 2026-12-11 (not posted), country General, theme eligibility/documents, hook 'Student health insurance abroad is not just another receipt.', length n/a (not built).

Non-series for comparison: 12-08 Germany 'watch this before you apply' 26176 views, 902 saves, 749 shares, 42.3 s watch; 12-10 Australia 2027 'watch this before you apply' 871 views, 5 saves, 3 shares, 16.8 s watch.

### 4b. Account trend (weekly row, written on the first run after each Sunday)

| Week ending | Followers | Followers gained | Followers lost | Reels views | Reels reach | Accounts engaged | Reels posted |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-08 (last 7 days, Instagram via Composio, all content) | 15 | n/a | n/a | 3321 (all views) | 2093 (all reach) | 67 | 10 |

### 4c. Learnings (newest first, one line each, with the day numbers behind it)

- 2026-12-11: no adjustment changed. The two non-series 'watch this before you apply' reels (12-08 Germany, 12-10 Australia) have far longer watch time than series reels; two data points, see section 7.

- 2026-12-10: Day 21 (4.3 s watch, 74.5% skip) was weaker than Days 19-20; one reel, so no adjustment changed. The non-series Germany 'watch this before you apply' reel (12-08) far outperformed the series.

- 2026-12-08: checklist/timeline reels earn the saves and shares (Days 17, 18, 11-19 timeline reel), and the 'Got a X offer?' hook has the worst skip rates (Days 11-13). Two adjustments added in section 5; re-check after 3 more reels. Day 18 (1254 views) is an outlier, so do not expect that level.

- 2026-11-10: baseline still forming (4 reels, tiny numbers, 100-160 views each); no style change. Day 4 got the most shares (15); Day 6 had the weakest 3 s rate (3.0) and watch time (2.3 s).

- 2026-11-11: baseline still forming (6 reels, 100-160 views each, 0-8 likes); no change. 3 s rate trending down on Days 6-7 (4.9, 9.3) vs Days 3-5 (10.9-18.5): watch whether it holds for 3 reels before changing hook style. Days 6-7 had the most documents/text-heavy openers.

- 2026-11-12: Day 8 (hook 'Got a German admission letter? That's not your visa yet.') has the best 3 s rate (29.4) and watch time (7.4 s) of all reels, and 11 shares. Single data point, so no adjustment yet; Day 9 reuses the same 'Got a X? That is not your Y yet.' hook pattern as a test (not an Active adjustment). Watch whether it holds for 3 reels.

- 2026-11-16: Day 9 reused the 'Got a X? That is not your Y yet.' hook but got a lower 3 s rate (14.6) than Day 8 (28.0) and 0 shares, so one strong reel does not prove the hook pattern; Day 10 uses it again as a third data point (not an Active adjustment). 7 reels, 100-165 views each: baseline still forming, no change. Days 6-9 all under 150 views; posting gap 11-13..11-15 (missed runs) may hurt reach.

- 2026-11-25: analytics not pulled, Metricool sign-in was refused (needs reconnecting). DM START not checked. No adjustment changed.

- 2026-11-26: analytics not pulled, Metricool sign-in refused again. DM START not checked. No adjustment changed.

- 2026-11-27: analytics not pulled, Metricool sign-in refused. DM START not measurable automatically (not checked). No adjustment changed.

- 2026-11-30: analytics not pulled, Metricool sign-in refused. DM START not measurable automatically (not checked). No adjustment changed.

Note 2026-12-05: analytics review not possible (Metricool sign-in refused); DM START not measurable automatically (Upload_Post is linked to a different Instagram account). No numbers added, no adjustments changed.

## 5. Active adjustments (the daily task applies these when it writes and builds)

Start empty. The task may add lines here when a pattern is clear (rules in section 6). You may edit or delete any line.

| Since day | Area | Adjustment | Based on |
| --- | --- | --- | --- |
| 23 | Payoff / format | End on a save-able checklist card; where the topic fits, prefer checklist or timeline formats | 11-19 timeline reel (non-series: 38 saves, 29 shares), Day 17 (4 saves, 2 shares), Day 18 (26 saves, 15 shares) |
| 23 | Hook | Do not open with 'Got a X? That is not your Y yet.' | Days 11, 12, 13: skip rate 82.2, 85.8, 72.5; avg watch 3.6-4.9 s |

## 6. How to decide what to change

Do not change anything on one data point. Be honest about small numbers.

1. **Baseline:** the median 7-day views and the median retention of all reels so far. With fewer than 5 reels with 72 h data, record the numbers and write "baseline still forming". Do not change style yet.
2. **Compare:** a reel is `Strong` if views and retention are both above the median, `Weak` if both are below, otherwise `Average`.
3. **Find the pattern (need at least 3 reels pointing the same way):**

| Signal | What to look at | Possible change |
| --- | --- | --- |
| Low 3-second view rate | Hook line, first scene | Shorter, bolder hook; start with the question or the common mistake; flash the hero word in the first second |
| Good 3 s rate but low retention | Middle of the reel | Cut the problem beat; faster scene changes; add a progress device earlier |
| High views, few saves/shares | Payoff | Make the payoff line more quotable; add a checklist card to save |
| Many saves/shares | Format worth repeating | Do more of that theme or prop family (checklists, timelines) |
| Many comments asking one thing | Content gap | Add that topic to the calendar |
| Low comments | CTA | Rewrite the first comment as a sharper question |
| DM START low but views high | CTA | Make the CTA scene longer and clearer; say "DM START" earlier |
| Retention drops at a known time | Scene at that time | Rework that scene type in the visual library |

4. **What the task may change on its own:** hook style, scene pacing within the 45-60 s range, prop family, theme order in the calendar, caption length, hashtag mix (max 8), first-comment wording, CTA wording and CTA scene length, which topics come sooner.
5. **What it must NOT change on its own (needs the user):** accuracy and compliance rules, the disclaimer line, the series name and numbering, the voice (Bunty), the 12:00 PM posting time, the video length limits, paid promotion. If analytics suggests one of these, add it to section 7 as a proposal.
6. After applying a change, add a line to section 5 and a line to 4c. Re-check it after 3 more reels. Remove it if results did not improve.

## 7. Proposals for the user (the task writes here; the user decides)

| Date | Proposal | Evidence | Status |
| --- | --- | --- | --- |
| 2026-12-10 | Test a series reel in the format of the 12-08 Germany reel (country-specific 'watch this before you apply', longer detail). Longer than 60 s would need your OK. | 12-08 Germany reel: 25031 views, 852 saves, 686 shares (one data point) | Open |

## 8. Daily analytics routine (what the 9:08 AM task does)

1. Read this file. Apply section 5 to today's script and build.
2. Pull Metricool data for every reel that has reached 24 h, 72 h or 7 d. Fill section 4a. Update 4b on the first run after a Sunday.
3. Count DM START per section 3.
4. Write the verdict, any new learning in 4c, and any adjustment in 5 (only when section 6 allows).
5. Put a short line in the push notification: yesterday's reel views, likes, comments, shares, saves, DM START, and the one change applied, if any.
6. If Metricool analytics fails, record the error here, carry on with the reel, and say so in the notification. A failed analytics pull never blocks posting.
7. Also copy the numbers into the Notion Reels Pipeline row for that day (Views, Likes, Comments, Shares, Saves, DM START count, Learnings) when the Notion connector is available.
- 2026-11-30 (04:55 UTC run): Metricool still refused; no numbers pulled. Upload_Post has only the Instagram account visa_man_diaries, not virtualvisa_ai: DM START not measurable automatically. No adjustment changed.
- 2026-12-01: Metricool sign-in refused; no numbers pulled. Upload_Post lists only Instagram visa_man_diaries, not virtualvisa_ai: DM START not measurable automatically. No adjustment changed.
- 2026-12-03: Metricool sign-in refused; no numbers pulled (n/a). Upload_Post lists only Instagram visa_man_diaries, not virtualvisa_ai: DM START not measurable automatically. No adjustment changed.
- 2026-12-04: Metricool sign-in refused; no numbers pulled (n/a). Upload_Post lists only Instagram visa_man_diaries, not virtualvisa_ai: DM START not measurable automatically. No adjustment changed.
