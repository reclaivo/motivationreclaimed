# Motivation Reclaimed — content engine & posting playbook

Faceless motivation channel. Instagram / TikTok / YouTube Shorts, all posted through Buffer via Claude's Buffer connector.
Business email: mr@reclaivo.com. Handles: @motivationreclaimed (IG, TikTok), @motivation_reclaimed (YouTube).

## THE ONLY STYLE: SKETCH + THE BEAR CUB (owner, 23–24 Nov 2026 — "only make videos like this")
Every video, from now on, is made in the SKETCH style with `make_sketch.py` + `engine_sketch/`. The old styles
(TOON3D, GOLD3D, STICK2D, make.py, make3d.py) are RETIRED — never use them again. Approved examples: `specs/031`–`040`.
- **Look (copy exactly):** pure black background. Everything is drawn in scratchy, hand-drawn white lines (several jittered
  passes per line, 10 fps "line boil" — built into `Sk`). Bodies are filled solid black with a white sketched outline.
  A hand-drawn ground line. NO scenery, NO gradients, NO colour, NO glow — minimal like the owner's reference video.
- **The character = THE BEAR CUB** (owner, 24 Nov 2026 — replaced the wolf, whose face "looked like the devil"; never
  draw the wolf again). Black bear cub, round ears, round head, big friendly white eyes, white muzzle with a small
  black nose and a small mouth, simple long body. Soft and kind — no spikes, no sharp angles, no angry brows.
  Drawn only via `bear_front(...)` (close-ups and medium shots, expressions `"sad" "tired" "neutral" "hopeful" "happy"`,
  `look=(x,y)` eye direction, `blink`) and `bear_side(...)` (rigged side view: `walk(phase,amp)`, `run(phase)`, `STAND`,
  `KNEEL`, `FLOOR_SIT`, `ARMS_UP`, blend with `mix(a,b,k)`, `facing=-1` to turn round, lift him with a smaller `gy` to
  jump). (`wolf_front`/`wolf_side` in older specs are aliases that now draw the bear.) Never invent another hero.
  Other figures are optional and rare (simple sketched outlines). If a story needs a pose that doesn't exist, change the story.
- **Filmmaking (like the reference):** hard CUTS between WIDE (tiny bear on a long line), MEDIUM (bear ~520 px tall) and
  CLOSE-UP (`bear_front(S, W/2, 2500, 1900, expr, look)` — face fills the frame, text above his ears). Something
  happens every 1–2 s. Use small sketched props from `engine_sketch.sketch`: `cloud` (rain), `sun`, `moon`, `star`,
  `plant` (sprout → tree with flowers), `flower`, `stairs`, `block`, `wall`, `sign` (signpost with a word), `counter`.
- **Text:** ONLY Amatic SC Bold (`assets/fonts/`, OFL) via `S.text(y, [lines], size)`, ALL CAPS, white, big
  (120–190 px), placed in the top band (y ≈ 220–520). One to four short words per card ("A BAD DAY", "NOT YET?",
  "TRY 2", "DAY 17"). Final card = the message, 2 short lines max ("BUILD IT" / "AGAIN."). Never put text over his face.
  Avoid characters the font lacks (no arrows/emoji).
- **Watermark:** "MOTIVATION RECLAIMED" is added automatically by `S.out()` (y≈1415, black edge) — never remove it.
  No on-screen CTA band in this style (the CTA goes in the caption).
- **Music (owner, 22–23 Nov): MUSIC ON.** Every short uses the owner's track `assets/music/owner/main_track.mp3`
  FROM 0:00 (never a random slice), mixed by `make_sketch.py` (volume 0.55, 0.5 s fade-out). No other music, never
  vidIQ or any generator. Don't promote music on screen (content rule below).
- **Length:** DUR 9.6 s (8–10 s allowed). Frame 0 must already show something + a text card (it's the thumbnail; no fade-in).

## CONTENT DIRECTION — UPLIFTING, NOT COMPARISON (owner, 22 Nov 2026)
The channel now makes people feel better. Each video = one warm, true message for someone having a hard time, told as
a tiny story of the bear: a setback / doubt → a small turn → hope. Examples already made: a bad day is not a bad life;
everything happens at the right time; small steps still count; rest is not quitting; build it again; you're not behind;
find one good thing; keep going even when nobody sees it; fall, get up, try again; look how far you've come.
More ideas live in `ideas.md` (use top first, remove once used, add new ones in the same spirit).
- NO "X vs Y" comparisons, lanes, races against others, "which one are you". NO money videos for now.
- Calm, kind, hopeful. Every story ends on the bear feeling better (smile, arms up, walking on).
- Never repeat a message, hook card or final line already in specs/ (check the last ~20).
- **NEVER promote or favour gambling, drinking or music (owner — absolute rule).** No betting, alcohol, pubs, music apps,
  headphones, instruments, playlists — in any frame, caption or hashtag.
- **Off-limits:** "alpha/sigma", manosphere, dating advice, anything that puts down any group. UK + US English.

## Making a video
1. Read `posted.md` and the last ~10 specs; pick the next idea from `ideas.md`.
2. Copy the closest spec from `specs/031`–`040` to `specs/NNN_slug.py`; write a NEW little story (3–5 shots, cuts
   wide/medium/close). A spec defines `DUR`, `CAPTION`, `frame(t)` → `S.out()`.
3. Preview once: `python3 make_sketch.py specs/NNN_slug.py --stills 1 3 5 6.8 8.8` → LOOK at
   `previews/NNN_slug_stills.png`: text readable and not over his face/ears, bear fully in frame, feet on the ground
   line / steps, nothing floating or passing through props, story readable without sound. Fix once if needed.
4. Render: `python3 make_sketch.py specs/NNN_slug.py` → `videos/NNN_slug.mp4` (~20 s). Then the QUALITY GATE.
5. Variety self-check every run: different message, props, shot order, hook card and ending from the last ~10.
   Put one line "Variety check: …" in the run report.

## RETENTION RULES (owner asked 2 Jan 2027, Instagram gets about 30 views per Reel while YouTube gets about 1,000)
Buffer data for the last 8 Instagram Reels (25 Dec to 1 Jan) showed 10 to 128 views, average watch time only 2.4 to 5 seconds of 9.6, and 0 shares. Account Status is clean (recommendable), so the fix is the video itself. Every new video must:
- Show the hook AND a movement in the first second (bear already doing something, text card already on screen). No slow wide opening shot: the first shot is a medium or close-up with an action.
- Change shot or action about every 1 second for the first 4 seconds, then let the story settle.
- Loop: the last frame should lead straight back into the first frame (same pose or same card idea) so replays count as watch time.
- Put a reason to send it in the video's last card or caption: about half of the captions use the sign-off "Send this to someone who needs it." (shares are the strongest signal for reach to non-followers).
The Friday run keeps a "Retention check" line in its report: first-second action yes/no, loop yes/no.

- **Speed (2 Jan 2027):** `make_sketch.py` now speeds every render up by 1.2 (9.6 s becomes 8.0 s) automatically. Keep DUR 9.6 in specs. Stock videos made before this were retimed the same way.

## QUALITY GATE — no bugged video is ever posted (owner requirement)
After rendering, run `python3 tools/qa.py videos/NNN_slug.mp4` and LOOK at every frame of `previews/NNN_slug_qa.png`.
(In this style blackdetect warnings on WIDE shots are expected — the frame is mostly black with thin lines; only fail
if a frame is truly empty.) Post only if: 1080×1920, 8–10 s; bear visible and readable in every shot; no text over
his face; all text fully on screen and readable; no limb through props/walls, feet on the ground; poses change smoothly
(no sudden wrong pose); props behave logically; content rule respected. Max 2 fix rounds; otherwise drop the concept and
make a simpler one by copying a proven spec (031–040). One line per video in the report: "QA: passed (checked N frames)".

## Captions (SEO, VARIED, human — avoids "inauthentic/repetitive content" flags)
There is NO fixed template. Every caption must read differently from the last ~10 in posted.md captions (see specs/).
- **First line = the title.** Unique, under 90 characters, contains a keyword (motivation, discipline, mindset, habits, self improvement, consistency…). YouTube uses it as the Short's title. Never reuse a title pattern twice in a row (e.g. not "Same X. Three people." again). Work the keyword into the sentence naturally — never tack it on in brackets like "... (discipline)" (21 Nov run did this on all 7; looks templated).
- **Body:** 1–3 short lines. Vary the structure: sometimes a reflection, sometimes one blunt sentence, sometimes a question, sometimes a tiny story. Sometimes no body at all.
- **Voice:** roughly half the captions in a quiet first-person voice — a man rebuilding himself, speaking plainly, like a note to himself. Examples of the RIGHT tone:
  - "Didn't feel like it today. Did it anyway. That's the whole secret."
  - "I used to wait for motivation. Now I just start and let it catch up."
  - "Nobody claps for the boring days. They're the ones that count."
  The rest: direct second person ("You don't need a new year. You need a Tuesday.").
  BANNED (cringe/hype): "grindset", "alpha", "king", "sigma", "hustle harder", "no days off", "rise and grind", ALL-CAPS shouting, emoji spam, "Day X of my journey" on every post, fake life details (jobs, family, money, illnesses), invented quotes from real people.
- **Sign-off:** optional and rotating — "Follow for more.", "Save this for tomorrow.", "Send this to someone who needs it.", or none. Never the same sign-off twice in a row.
- **Emojis:** 0–2, varied. 🏺 occasionally, not every time.
- **Hashtags:** 3–5, rotated. Always 1–2 core (#motivation #discipline #mindset) + 2–3 from the pool, matched to the concept:
  #selfimprovement #motivationalvideo #consistency #habits #selfdiscipline #growthmindset #nevergiveup #mentalstrength #personalgrowth #dailymotivation #success #comeback #healing #patience #progress #animation #mentalhealth #positivity #hope #youvegotthis
- Save the caption as `CAPTION` in the spec (so future runs can check for repetition).

## Posting (Buffer — via Claude's official Buffer connector; no Zapier, no Publer)
Buffer channels (the free plan allows exactly these 3): Instagram @motivationreclaimed, TikTok @motivationreclaimed,
YouTube @motivation_reclaimed. Business email: mr@reclaivo.com.
1. `git add` the spec + video, commit, `git -c push.negotiate=true push`. The GitHub repo MUST be public. Video URL
   (jsDelivr CDN; PIN THE COMMIT with `git rev-parse HEAD`, because `@main` is cached for hours and can serve an old file):
   `https://cdn.jsdelivr.net/gh/reclaivo/motivationreclaimed@<commit-sha>/videos/<file>.mp4`
   Fallback if Buffer can't fetch it: `https://raw.githubusercontent.com/reclaivo/motivationreclaimed/<commit-sha>/videos/<file>.mp4`
2. Buffer connector: schedule ONE post per video to ALL THREE channels (one multi-channel post, or one post per channel —
   whatever the connector's scheduling tool supports): media = the video URL, text = CAPTION, time = the slot (UK time,
   converted to UTC correctly for GMT/BST), and for YouTube a title = the caption's first line (max 100 characters).
   On the very first run only: list the Buffer channels once, write their IDs on the "Buffer IDs" line below, commit.
   **Buffer IDs:** Instagram `6b1c683f5ead0a865d9d057f` · TikTok `6b1c68875ead0a865d9d0938` · YouTube `6b1c6aa85ead0a865d9d21ba` (Buffer connector BufferMR, org 6b1c67c238776703a7611413, account mr@reclaivo.com)
3. If a call times out, do NOT retry blindly — check the Buffer queue for that post first; retry only if it is missing.
   Never create duplicates.
4. Append a line to `posted.md`: `NNN | slug | FORMAT | scheduled_at (UTC) | concept one-liner`. Commit + push.

## Schedule — ONE post EVERY day at 12:00 UK, never skip a day (owner, 15 Dec 2026: "we are only to be posting once a day")
- Time: **12:00 UK** (Europe/London) every day, all three channels. NO 21:00 posts (YouTube returns a daily-limit error; Buffer allows 1 post a day on it).
- Buffer FREE allows max **10 scheduled posts per channel at a time** (about 10 days). Never queue more than 10 per channel.
- **WEEKLY STOCK SYSTEM (owner, 18 Dec 2026: "run the top-up once a week on Friday night, make extra posts, save the rest in GitHub and use the
  Buffer API key to keep scheduling them").** Claude works ONCE A WEEK; GitHub does the daily scheduling for free.
  - **Friday night run (21:47 UK):** make NEW videos (full creative run: ideas.md, preview sheet, render, QUALITY GATE) until the stock holds
    **14 ready videos** (`python3 tools/stock.py status`; first run: 14, then about 7 a week). For each video: commit the spec + video, write its full
    caption (title line under 90 characters, body, optional sign-off, optional "For enquiries" line, 3-5 hashtags, all caption rules below) and run
    `python3 tools/stock.py add NNN_slug "<caption>"`. Do NOT schedule in Buffer and do NOT write posted.md lines for stock videos: the Action does both.
    Also top up `captions_bank.json` if under 15 unused captions remain. Commit + push (`git pull` first, the Action pushes too).
  - **GitHub Action (every day 12:30 UTC, no Claude usage):** `tools/autofill.py` fills every empty 12:00 slot up to today+9 days (the Buffer cap) from the
    stock, oldest first, on all 3 channels, logs `STOCK` lines in posted.md and marks the item scheduled in `stock.json`. Videos stay in the repo until
    their post time has passed (Buffer fetches the URL later); the Action removes them 3 days after.
  - **Sunday backup check (10:17 UK, cheap):** `git pull`, `python3 tools/stock.py status`. If 7 or more are ready: reply "Stock OK." and stop. Also read
    the last Action run (unauthenticated `https://api.github.com/repos/reclaivo/motivationreclaimed/actions/runs?per_page=3`); if it failed, report it.
    Otherwise (fewer than 7 ready, so Friday failed or was short) do the full Friday run now.
  - **If Claude is out of usage for weeks:** stock (14) + Buffer queue (10 days) is about 3 weeks of cover, then the Action falls back to RECYCLE MODE.
- Read posted.md for the last scheduled slot; never leave a gap, never double a slot, never two posts on one day.
- Publer is gone (owner deleted its queue on 11 Dec 2026): every slot is ours. A slot already in posted.md is taken.

## RUN LOGGING AND NEVER-SILENT RULE (owner, 20 Dec 2026: "this needs automation not my involvement")
Every scheduled Claude run (Friday stock run, Sunday backup) MUST: (1) as soon as the repo is cloned, append "<UTC time> | <task> | started | stock <n> ready" to `reports/claude_run_log.md`, commit and push (git pull --rebase first); (2) append one line after every step (status read, each video rendered and QA checked, each `stock.py add`, each push); (3) never end silently: if blocked (no repo access, permission, usage limit, tool missing, push fails), write the exact error text to the log and push it if possible, say it in the final report, and continue with whatever is still possible; (4) a Friday run is not finished until 14 videos are in the stock, a Sunday run not until at least 7 are, unless a blocker is logged.

## NEVER-EMPTY SAFETY NET (owner, 11 Dec 2026: "make sure queue never runs out, have backups, in case the weekly limit is hit")
Layers, cheapest first. Goal: the Buffer queue never runs dry.
1. Friday night run makes the stock (above). 2. Sunday backup check repeats it if Friday failed.
3. **GITHUB ACTION** (`.github/workflows/queue-topup.yml`, `tools/autofill.py`, uses the repo secret `BUFFER_API_KEY`, never in chat or files) drains the
   stock into Buffer daily. When the stock is empty it uses **RECYCLE MODE** itself: only if under 48 h are queued, it re-renders the oldest-used specs
   (31+, unused for 14+ days), QA-checks them and schedules them with a fresh caption from `captions_bank.json` (each used once), logging `RECYCLE` lines.
4. **RECYCLE MODE for Claude** (when a run is short on usage): pick the oldest-used specs in `specs/031`-`059`, render with `python3 make_sketch.py`,
   run `tools/qa.py` (pass/fail), write a NEW caption, add to the stock with `tools/stock.py add`. Same message, new caption, never the same caption twice.
5. If even that fails (connector down, repo down): say so in the report; the Sunday check continues.
Always keep spare ideas in ideas.md so a run never has to invent from nothing.

## If Buffer is unavailable (connector down / errors)
Still make, render, QA, commit and push the videos; log each `NNN | slug | FORMAT | PENDING (buffer unavailable) | planned_slot | concept`.
The Action or the Sunday check schedules them later (past slots move to the next free slots). Don't retry in a loop.

## Enquiries line (owner rule, 20 Dec 2026)
- About **1 in 5** captions end with one low-key line before the hashtags: exactly "For enquiries: mr@reclaivo.com". Never two in a row; log `SERVICE` in the posted.md concept line.
- NEVER mention Pixevon, animation services or custom animations in any caption, hashtag, title or on screen. The owner banned it.

## Monthly analytics check (1st of each month, separate scheduled task)
Use the Buffer connector's analytics/insights tools for last month (if it has none, write that in insights.md and stop):
followers and views per channel, best and worst posts matched to posted.md (format/topic). Overwrite `insights.md` with
3–5 plain rules for next month. Video runs read `insights.md` first and lean towards what works, within the variety rules.

## Housekeeping (keeps the free GitHub repo small)
- Buffer fetches each video when the post is created, so old video files are no longer needed.
- Videos posted through the Buffer API (GitHub Action) must stay in the repo until the post time passes (Buffer fetches the URL later); the Action removes them 3 days after.
- At the start of every run, `git rm` any `videos/*.mp4` whose post went out more than 7 days ago (per posted.md). Keep specs and logs.

## Keeping credits low
- One preview sheet per video (plus at most one re-check after a fix), one render. No extra re-renders unless something is visibly broken.
- Reuse/extend engine helpers instead of writing new drawing code per video.

## YOUTUBE ROUTING (owner, 30 and 31 Dec 2026)
Buffer's Free plan refuses automatic YouTube posts, so the GitHub Action posts Instagram and TikTok only. YouTube Shorts post every day at 12:00 UK in two layers, both free, neither needs a connector in the scheduled runs:
1. **Metricool** already holds 31 Dec to 14 Jan (specs 076 to 090, blogId 9461625). Do NOT add anything more there from scheduled runs (the Friday and Sunday tasks have no Metricool connector).
2. **Zapier MR workflow "Motivation Reclaimed YouTube daily 12:00 UK"** (id 01a2c9b2-8279-7958-b2cd-10fd40a436da, enabled 31 Dec, tested: private test upload landed on channel UCwWCbjEHL8HXg5pFBWQrqWg). Every day at 12:00 Europe/London it reads `youtube_queue.json` from this repo (raw GitHub, main) and uploads the entry whose `date` is today as a public Short; no entry means it skips and uses no upload task. About 1 Zapier task a day, 100 a month available.
**Every Friday and Sunday run (no connector needed):** for every date from 15 Jan 2027 onward that has a ready video and no entry yet, up to 14 days ahead, run `python3 tools/yt_queue.py YYYY-MM-DD NNN_slug "<title under 100 chars>" "<caption>"` (use the stock caption; title = its first line), then commit and push `youtube_queue.json` and the video first. One entry per date, never double a day, never a date that Metricool already holds (31 Dec to 14 Jan). The video must already be committed and pushed before queueing. Keep the same video for Instagram, TikTok and YouTube on a date where possible, but YouTube dates must never be left empty: if the stock is empty, RECYCLE an older spec with a new caption.
Never use Buffer (refuses YouTube), Schedule_Chill (linked to another channel) or Windsor for this channel. Do not run Zapier MR calls by hand; the workflow does the uploading. If the workflow fails, Zapier shows it in the run history at https://zapier.com/workflow/01a2c9b2-8279-7958-b2cd-10fd40a436da .
