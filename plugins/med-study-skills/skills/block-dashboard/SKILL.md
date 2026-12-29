---
name: "block-dashboard"
description: "Use when the student wants their Block Dashboard updated: plan the study week from their calendar, add lectures or questions to the bank, switch to a new block or exam, or check weak spots."
---

# Block Dashboard

The student runs each block from one Claude artifact, the **Block Dashboard** (built from `../study-system/templates/block-dashboard-template.html`; how to fill it is in `../study-system/templates/DASHBOARD.md`). Tabs: Week plan (drag-and-drop day columns), Questions (professor + generated bank with filters), Weak spots (accuracy by topic, missed list), Answer-key fixes, and Look (theme).
- **Layouts:** Week plan = Board / List / Timeline / Calendar / Chart; Questions = One at a time / List; Weak spots = Bars / Tiles. The choice is saved to the database doc `settings/views` (and localStorage `bd.views`), so it follows the student across devices. Timeline places tasks by their `time` field ("8 AM", "2–3 PM", "9:30–11 AM"); give calendar events and timed study blocks a `time` when planning the week. The card editor (✎) has a time box too. Keep all of them working when editing the page.

## 0. Read the profile first
From `student-profile.md`: the dashboard link, daily study caps, planning day, life blocks, study style (guide vs. lectures), Anki type, third-party resources, and "never do" rules. From `course-map.md`: courses, exams, lecture list, folder layout.
- **One dashboard per term.** Always update the saved link; never publish a second one. Older blocks' dashboards stay as they are unless asked.
- If the student set up a weekly planning scheduled task, it points at this link; update its prompt if the link ever changes.

## How the page is built (read before editing)
- Read the live page with the Artifact `read` action and edit THAT HTML every time. Don't rebuild from scratch: the student may have adjusted things. If a publish conflicts, rebase onto the live copy and reapply your edits as exact string replacements.
- To move the page to a newer template, use `update-dashboard`; that is the one case where the page is rebuilt from the template.
- Settings at the top of the main script: `CONFIG` (block name, courses, weeks, header text), `EXAMS` ({date, name, when}; months are 0-based), `CAP` (minutes), `DAYS` (computes the current Mon–Sun week; leave it).
- Look: the `THEME` block or the Look tab (see `style-dashboard`). Don't edit the CSS.
- Question bank: JSON inside `<script type="application/json" id="bankdata">`; figures are separate files in `img/`, and `<script … id="imgdata">` maps each name to its path (see "Pictures" in `../study-system/templates/DASHBOARD.md`; a page holds about 16 MB at most, so don't embed new ones as base64). Escape `</` as `<\/` when inlining.
- Capabilities: `db` (with the rules `{"path":"","read":"admin","write":"admin"}, {"path":"reports","read":"view","write":"admin"}`) + `sample` + `user` + `mcp` (`{"servers":[{"server":"Study requests","tools":["send_request"]}]}`). Republishing the page keeps them; if you ever re-declare, pass all four and keep both rules.

### Week plan features (keep them working)
- Day columns with a study-minutes bar against the cap, an "Add a task · mins" box per day, drag-and-drop, a Move dropdown, ✕ remove (click twice), checkboxes, and a "Last week" column for unchecked older tasks.
- **Edit a card (✎):** inline form (title, minutes, type, notes). Enter saves, Esc cancels; saving merges `{title, mins, kind, note}` so `url`, `topics`, `action`, `time` are kept. The draft is kept in state on every keystroke so a database refresh doesn't wipe it.
- Card extras: `note` (small text), `url` (https only → "Open ↗"), `topics` ("Start →" opens the Questions tab filtered), `action:'retry'` ("Open misses →"), `action:'errata'` ("Open fixes →"), `action:'drill'` ("Start drill →", opens Today's drill).

### Questions tab features (keep them working)
- Filters: Course, Week, Source (Professor / NBME-style / Objective check / Lecture tutor, plus any extra `src` types the bank has), Show (All / Unseen / Done / Missed / Flagged / Missed while learning), topic checkboxes, shuffle.
- **How sure?** row under the options before Submit (Knew it / 50/50 / Guess / Unsure / Forgot, keys 1–5), saved as `conf`. After Submit the card shows "You said: …", or "Confident miss" when she picked Knew it and got it wrong. Questions missed in a lecture session carry a "Missed while learning" chip; Weak spots shows "N from learning" per topic and tags them in the missed list. **Done** reopens an answered question with the earlier pick and full explanation; "Try again" resets it.
- **Sticky current question:** after answering, the question stays on screen even if it no longer matches the filter, until Next/Prev.
- **Strikethrough** per option (⊘, right-click or Shift+letter), saved on the device.
- **Ask about this question:** a chat panel using the `sample` capability. Each call sends the question context (after Submit also the pick, key, explanations, sources, errata) plus the last ~10 turns. Before Submit it never reveals the answer unless asked. Quick chips before/after Submit. Hidden when `sample` is unavailable. It can't see question images.
- **Explanation after Submit:** verdict → summary → "Every answer choice" with Correct./Wrong. for every option → professor's rationale (if any) → Source line → answer-key fix → heads-up note.

## Data (artifact database, edit with the artifact data tool)
- If the page shows "Left out because the saved record is damaged: …", fix those records (format rules in `../study-system/templates/DASHBOARD.md`). Never delete the dashboard to fix a problem: that deletes the answers.
- `tasks/{id}`: `{title, day:'YYYY-MM-DD'|'later', kind: anki|qs|review|life|cal|setup, mins, order, done, topics?, time?, note?, url?, action?:'retry'|'errata'|'drill'}`. Only `anki`, `qs` and `review` count toward the cap.
- `attempts/{questionId}`: `{picked, correct, ts, tries, flagged, conf, phase, history, rating, recRating, ivl, prevIvl, due}`, written by the page. After each answer the page sets a recommended review rating (missed → Again, right but unsure → Hard, right and sure → Good); she can change it to Again/Hard/Good/Easy, which sets `due` (YYYY-MM-DD). The "Due for review" filter and the daily drill use `due`. After a confident miss the answer screen says which one it is on that concept ("This is your second confident miss on …"), counted across every question sharing the same `concept`, so keep `concept` wording identical when you retest an idea. `examResults/{COURSE}-{EXAM}` (written by the exam-results skill) feeds the **Exam results** tab: score vs. class chart, disciplines, live vs. recorded, professors, and the board-review list. When planning the week, if `examResults/*` exist, mention one weak discipline or modality to watch (≥3 questions). Questions may also carry `approach` (a decision-path diagram) and `sim` (sliders with computed outputs); see the daily-drill skill for their shape. `conf` is the student's confidence (knew/5050/guess/unsure/forgot/null) from the "How sure?" buttons (keys 1–5); `history` keeps the last 20 tries `{picked, correct, conf, ts, phase}`. `lecture-tutor` also writes attempts for questions answered in chat, with `phase:'learning'` and `missedWhileLearning`; the page keeps that flag on later tries. Otherwise read-only for Claude unless asked.
- `questions/{id}`: questions written by `lecture-tutor` (`src:'lt'`), in the bank format plus `lo` and `phase`. The page loads this collection live and merges it into the bank (a `bankdata` question with the same ID wins; malformed docs are skipped), so no republish is needed. Their source button is "Lecture tutor".
- `lectures/{lectureId}`: lecture progress from `lecture-tutor` (`status` in_progress/taught/completed, objectives, `missedWhileLearning`). Only `completed` lectures feed the daily drill.
- `settings/theme`: the Look tab's saved theme.
- Write tasks in one batch (≤50 writes). Never hard-code tasks in the page. Read all tasks before planning; some future-dated ones may already exist.

## Question bank format
`{id, course, src, wk, week, num, prof, topic, lec, intro, stem, opts:[[letter,text]], ans:[letters] (2+ = select all that apply), exp, img:[filenames], errata, hint, why:{letter:'Correct. …'|'Wrong. …'}, ref, note?}`
- `src`: `prof` (professor practice questions), `claude` (NBME-style questions Claude wrote; put any style label like "Bootcamp-style" in `lec`, not a new src), `oc` (objective checks). Add other `src` types only for real extra sources (e.g. upperclassman sets the student is allowed to use) and give each a Source button and label.
- **Verbatim vs. not:** professor practice questions and materials the school shares can be copied in. Published or paid banks (UWorld, AMBOSS, textbook review tests, outside quiz sites) are **never** transcribed: link them as tasks (`url`) and turn the student's misses into new questions on the same concept.
- **Every question needs `why` for every option and a `ref`**, professor questions included. Cite slide/page, e.g. "(S12 slide 14)", "(Lecture 26 p.8)"; mark anything not from the student's files with †. For big batches, split the lectures across a few sub-agents (see `../study-system/prompts/`), save as you go, then validate: every option explained, Correct/Wrong matches `ans`, numeric options ascending. For exam-critical batches, have a separate agent solve every question blind and flag wrong keys.
- `note` = a wording caveat ("Heads up"); `errata` = a real answer-key problem (Answer-key fixes tab).
- **IDs never change** (answer history is keyed by them) and existing options are never reordered. Use a readable scheme per course and source, e.g. `CARDIO-W03-PQ-4` (professor), `CARDIO-C-12` (Claude), `CARDIO-W03OC-S14-2` (objective check). Shuffle each new batch with its own seed so older questions keep their letters.
- When a new block starts, keep old questions; the Course filter separates them.

## Weekly plan (on the profile's planning day)
First run `update-dashboard`: it checks that the skills in use and the dashboard are current, and says nothing if they are.
0. **Back up first:** save the dashboard database to `Backups/` (`../study-system/templates/DASHBOARD.md`, section 5). Do the same before any change to the page.
1. **Calendar:** read the connected calendar for the week (or the fixed events the student pasted). Timed events go on the board as `cal` cards and don't count toward the cap.
2. **Load per day:** the profile's cap on free days; busy class days get only Anki + about one lecture or question block. Leave buffer.
3. **Every study day**, matched to the profile:
   - Anki reviews for every active course.
   - Per lecture, in order. Reads a guide: `review` "Read guide: S##: Title" → `qs` "Objective check: S##" (≤20 Qs) → `anki` "S## cards". Watches lectures: `review` "Watch S##" → `anki` → questions.
   - Professor practice questions 1–2 days before each quiz; NBME-style sets in the weeks before the exam.
   - A question block tied to what was just learned (`topics` so "Start →" opens the right filter).
   - "Review today's misses" (`action:'retry'`).
   - Third-party videos from the watch list (`video-watch-list`), if the student uses them.
4. **No ping-pong between courses:** the course whose exam is NOT next still gets a daily floor (its Anki + at least one lecture). Ramp the next-exam course up over the last 5–7 days.
5. **Life blocks are scheduled, not leftovers:** workouts, work, family, faith and other commitments from the profile get their own cards.
6. **Setup reminders** (`kind:'setup'`): weekly materials pull (or upload), Anki sync, anything the course map says is coming (lab guide, case packets).
7. **Exam week:** last day = Anki + retry all misses + skim summaries + read answer-key fixes + rest.
8. Move unfinished past tasks forward only when asked (or mention them); never delete the student's own tasks. She can also do it herself with **Catch up** on the Week plan. It treats `cal` and `life` tasks as fixed, so give every real commitment one of those kinds, and it uses `CAP`, `EXAMS` and the course names in `CONFIG.courses` to decide what fits and what is urgent.

## Objective-check questions (if the student reads guides)
After reading a guide section, the student does that lecture's objective checks, then Anki.
- 2–3 questions per verbatim objective (respect lecturer notes like "not tested") + 1–2 per "this is tested" transcript signal; hard cap 20 per lecture; single best answer, 5 options, `why` for every option.
- Fields: `src:'oc'`, `wk:'Week N'`, `lec:'S##: Title'`, `topic` = that session's topic. Brief: `../study-system/prompts/objective-check-questions.md`.

## Adding a week's questions
1. Get the professor practice-question PDFs (with answers) and lecture PDFs from the folders in the course map.
2. Parse professor questions (`../study-system/prompts/professor-questions-parser.md`) and write gap questions (`../study-system/prompts/nbme-style-questions.md`).
3. Map each to a short, reused topic name and lecture ID; write `why` + `ref`.
4. Merge into `bankdata`, add figures as files in `img/` and map them in `imgdata`, keep existing IDs and options untouched, republish to the same link.
5. Check: syntax-check the script; every `ans` letter exists in its `opts`; no existing question changed; spot-check new answers against slides; smoke-test the Questions and Week plan tabs; screenshot desktop and phone width.

## Weak spots check-in
List `attempts`, join with the bank, report accuracy by topic (lowest first), misses and flagged questions. Offer options (drill misses, cards for the weakest topic, a mini review sheet) rather than prescribing.

## Working with the student
- Tone and preferences come from the profile; default to warm, brief, leading with what changed.
- Give options, not prescriptions. Implement directional feedback cleanly.
- Outside question banks with no connector: the student logs block scores or missed topics, and Claude turns misses into cards or questions.
