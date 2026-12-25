---
name: "daily-drill"
description: "Use when the student's morning drill runs (a scheduled task such as \"run my daily drill\"), when she asks for today's drill, an exam-week drill or a bigger or smaller drill, or when she asks how she did on a drill."
---

# Daily Drill (cumulative, every morning)

One drill a day, built from every lecture she has **completed** in the active exam block, saved to her Block Dashboard. She answers it there (with her "How sure?" rating), the page saves every answer, and tomorrow's drill reads those results. No HTML file, no download button, no pasting results back: the dashboard database is the only place results live.

## 0. Read first
1. `student-profile.md`: drill size, exam-week preference, board target (e.g. COMLEX Level 1 / USMLE Step 1 and the date), dashboard link.
2. `course-map.md`: the **active exam** (the next exam date from today), its date, and its `pharmHeavy` flag. No flag: suggest one from the lecture titles (about a quarter or more of the exam's lectures are pharmacology → yes), use that today, and say so in the message.
3. The dashboard database, with the artifact data tool:
   - `lectures/*`: status, objectives (`slideSupport`, `mastery`).
   - `questions/*` plus the page's `bankdata`: every question's `lec`, `lo`, `concept`, `drill`, `slice`.
   - `attempts/*`: `picked`, `correct`, `conf`, `phase`, `missedWhileLearning`, `history`, and the review schedule she set on the dashboard (`rating` Again/Hard/Good/Easy, `due` date).
   - `drills/*`: the last 7 days (for no-repeats) and the most recent one (for its `carryover`).
   - `tasks/*`: so the drill card doesn't duplicate one already there.
   - `examResults/*`: her real exam scores (from the exam-results skill), for the board slice.
4. The slides (and transcript, if any) of each eligible lecture, from the course map's folders. Questions come from these, not from memory.

If something can't be read (no database, no slides for a lecture), say so in the message. Never invent completions, objectives or results.

## 1. Which lectures are in
- **Eligible:** `lectures/{id}` with `status:'completed'`, belonging to the active exam. Nothing else: not `in_progress` or `taught`, not uploaded-only files, not other exams (unless she asked for cumulative material).
- **Objectives:** test only those with `slideSupport` `yes` or `partial`. For `partial`, stay inside what the slides show. Flag `none`.
- **Newly eligible** = completed since the last drill. **Carryover** = the last drill's `carryover` list; those lectures go first today.
- No eligible lectures: write no drill. Tell her in one line which lecture to finish (the mastery pass) to start the drill.

## 2. Size and the two slices
| | Normal day | Exam week (the 7 days before the exam) |
|---|---|---|
| Questions | 25–30 (profile can set it) | 25–30, or 32–35 if the profile or she asks for it |
| **Core** (curriculum level) | about 85% | everything except the board slice |
| **Board slice** | about 15% (4–5 questions) | 2–3 questions |

**Core questions: challenging, about 1 minute each.**
- Stem 1–4 sentences: a short case or a direct mechanism question. 1–2 reasoning steps.
- The challenge comes from a hidden step ("this cell resorbs bone → which lineage?") and two plausible answers, not from length.
- Content: only her slides and transcript. Use the lecturer's wording and numbers.
- No padding: every detail in the stem is either needed or the clue.

**Board-style questions: about 2 minutes, never a 10-minute wall of text.**
- A full vignette (age, presentation, key findings, a lab or two), 2–3 linked steps, COMLEX/USMLE style. On COMLEX-style items, add an osteopathic angle where it fits naturally.
- Built on an eligible lecture's concept; may connect to closely related board material. Anything not in her files gets a † in `exp`.
- **Lean toward her weak disciplines:** if `examResults/*` exist, pick at least half of the board slice from disciplines where, across all exams, she's under 70% or below the class average (only with ≥3 questions). Say which in `allocation.boardFocus`.
- **Between blocks or after an exam** (no completed lectures in a new exam yet): 1–2 board-style questions may come from `needs improvement` objectives of finished exams. Mark them `board-review`.
- `slice:'board'`. Spread them through the drill (about every 6th question), not all at the end.

## 3. Picking today's questions
Work by **concept** (`concept` on each question; group earlier questions on the same idea). When you retest an idea, copy its `concept` text exactly from the earlier question: the dashboard counts confident misses and builds the concept history by matching that text. Fill the drill in this order, then order it (step 4).
1. **Board slice** first (its count from section 2), from the eligible lectures, preferring concepts she has answered correctly in core form.
2. **Confident misses:** any concept whose latest answer was wrong with `conf:'knew'`. Each gets **one** changed-angle question (two if it's her second confident miss on that concept), first in the drill.
3. **Missed while learning:** concepts with `missedWhileLearning` that aren't cleared yet. **Cleared** = answered correctly on two different days after the lecture, from different angles, with `conf` `knew` or `5050` (a correct guess doesn't count). Steps 2 and 3 together (count each question once) fill **at most 30–40%** of the drill; aim for 30%. If more are open, take the oldest first and leave the rest for tomorrow.
4. **Due for review:** questions whose `due` is today or earlier (she rated them on the dashboard) get a new-angle question on the same concept, oldest `due` first. Count them toward this step, not the 30–40% cap.
5. **Other misses and shaky answers:** wrong with `unsure`/`guess`/`forgot`, and correct with `guess`/`5050`/`unsure`. Mechanism-first questions for the misses; tell-the-two-apart questions for the shaky ones.
6. **Coverage:** every eligible lecture gets **at least 2 questions** (carryover lectures first), then untested objectives, then objectives not retrieved in the longest time. Professor emphasis (on-slide markers, "this is tested" in the transcript) breaks ties.
7. **Mastered** (correct with `knew` on two different days): a few, from new angles, so they stay in rotation.
8. **Pharm-heavy exam only:** at least 4–5 pharmacology questions per drill (drug class, mechanism, selectivity, effects, uses, contraindications, adverse effects, interactions, telling related drugs apart, predicting what happens after giving, blocking or stopping a drug). Otherwise pharm lectures rotate like any other.

If a lecture can't get its 2 questions today, put it in `carryover`: it goes first tomorrow. No eligible lecture is ever dropped from the block.

## 4. Writing the questions
- **Never repeat** a question from the last 7 days, or reword one. A returning concept needs a different `angle`: a different presentation, deciding clue, pathway change, experiment, comparison, reversed direction (mechanism → finding, then finding → mechanism), or a link to another objective.
- Five options A–E, one clearly best. At least two plausible distractors drawn from real confusions in her lecture. Options parallel in length and specificity; the correct one isn't the longest. Correct letters spread evenly across A–E over the drill, with no runs.
- Every question tests at least one official objective (`lo`, verbatim numbering from `lectures/{id}`). Link two objectives when it's natural.
- Do not reuse the professor's practice questions. They're her real check.
- **Every question carries, in its own fields:**
  - `why`: every option, starting "Correct." or "Wrong.", with a slide citation.
  - `exp`: the mechanism step by step, in plain language.
  - `clue`: the deciding clue in the stem.
  - `alt`: what would make the most tempting wrong answer correct (only when her sources support it; else omit).
  - `remember`: one short rule.
  - `ref`: slides cited, e.g. "S14 slides 30–31".
  - `approach` (most questions): the decision path to the answer, drawn on the answer screen. `{"tip":"Don't start by recalling the label; find which variable changed.","ask":"Which variable changed?","branches":[{"title":"Cardiac output","formula":"HR × SV","state":"Increased here","leads":"Central","note":"Correct for this question","hit":true},{"title":"O₂ extraction","formula":"A–V O₂ difference","state":"Unchanged here","leads":"Peripheral","note":"Not the mechanism here"}]}`. 2–4 branches, exactly one `hit`.
  - `sim` (when the concept is a relationship you can compute: an equation, a flow, a dose): sliders she drags to see the mechanism. `{"note":"Baseline: HR 180, SV 100 mL, A–V O₂ 15 mL/dL","inputs":[{"id":"sv","label":"Maximal stroke volume","unit":"mL","min":80,"max":140,"step":5,"value":100},{"id":"avo2","label":"A–V O₂ difference","unit":"mL/dL","min":10,"max":20,"step":1,"value":15}],"outputs":[{"label":"Maximal cardiac output","unit":"L/min","expr":"180*sv/1000","dp":1},{"label":"VO₂ max","unit":"L/min","expr":"180*sv/1000*avo2/100","dp":2}],"start":"Baseline: no adaptation yet","presets":[{"label":"This question","set":{"sv":130},"say":"SV up, extraction unchanged → central adaptation"}],"caption":"Illustrative numbers, not from the lecture."}`. `expr` may use input ids, numbers, + − × ÷ ^, parentheses and log, ln, exp, sqrt, abs, min, max. Use her slides' numbers when they exist; otherwise say so in `caption`.
- **Check before saving:** every `ans` letter exists in `opts`; `why` covers every option and matches `ans`; letters are balanced; no stem repeats a 7-day stem or concept + angle; core stems are 1–4 sentences.

**Order:** confident-miss repairs first, then rotate lectures every 3–5 questions, with board-style questions spread through.

## 5. Save (artifact data tool, one batch)
**Questions** in `questions/{id}`, ID `<COURSE>-<EXAM>-DR-<YYYY-MM-DD>-<nn>`:
```json
{"id":"PHYS-E2-DR-2027-01-12-01","src":"drill","drill":"2027-01-12","slice":"core|board",
 "phase":"drill","course":"Physiology","wk":"Exam 2","topic":"Channel states","lec":"S14: Excitable Cells and Membrane Potentials",
 "lo":["LO 1"],"concept":"inactivated vs deactivated Na+ channel","angle":"voltage-clamp experiment",
 "stem":"…","opts":[["A","…"],["B","…"],["C","…"],["D","…"],["E","…"]],"ans":["B"],
 "why":{"A":"Wrong. …","B":"Correct. …","C":"Wrong. …","D":"Wrong. …","E":"Wrong. …"},
 "exp":"…","clue":"…","alt":"…","remember":"…","ref":"S14 slides 30–31","hint":"","img":[],"errata":"","note":""}
```
**The drill** in `drills/{YYYY-MM-DD}` (the dashboard's "Today's drill" reads this):
```json
{"date":"2027-01-12","exam":"Physiology Exam 2","examWeek":false,"size":28,
 "questionIds":["…-01","…-02"],
 "coverage":{"eligible":["S14","S15","S16"],"newlyEligible":["S16"],"today":["S14","S15","S16"],
   "deferred":[],"notEligible":{"S17":"in progress (slide 14 of 34)"},"issues":["…"]},
 "allocation":{"byLecture":{"S14":9,"S15":10,"S16":9},"board":4,"confidentMiss":2,"missedWhileLearning":6,"pharm":0,"pharmHeavy":false},
 "carryover":[],"note":""}
```
**A task card** for today (skip if one exists): `tasks/drill-{YYYY-MM-DD}` = `{"title":"Daily drill · 28 questions","day":"YYYY-MM-DD","kind":"qs","mins":<about 1 per core + 2 per board>,"order":0,"action":"drill","done":false}`.

Never edit `lectures/*` or existing attempts. If a lecture record looks wrong (objectives missing, text cut off), list it under `issues` and in the message.

## 6. The message (short)
At most 8 lines:
- "Today's drill is ready: 28 questions (24 core + 4 board-style), about 32 min. Open it from today's card on your Week plan, or Questions → Today's drill."
- Yesterday in one line: score, confident misses, and right-but-unsure answers. No results yet: say so.
- New today, carried over, and anything she needs to answer (one line each, only if there is something).

## 7. "How did I do?"
The dashboard shows the report when she finishes (score, by lecture, by objective, confidence vs. accuracy, confident misses, right-but-unsure). When she asks in chat, read `drills/{date}` and its attempts, then add what the page can't:
- **Misconceptions to repair**: confident misses and what they have in common.
- **Discrimination points**: pairs she keeps confusing.
- **Missed-while-learning progress**: which concepts cleared, which are still open.
- **Next drill priorities and carryover.**
- **Anki** (if an `ankiBlocks` doc exists): confident misses and repeat misses are real gaps; write their cards as `pending` (`block-anki` section 3, duplicate check first) and say how many are waiting for tonight's export.
- **Coverage**: objectives still untested. A high score isn't exam readiness while objectives remain untested.

Distinguish understanding (correct + knew it, twice) from recognition (correct once), guessing (correct + guess) and memorization (same concept, same angle).

## Quick reference
| Step | Rule |
|---|---|
| Eligible | `lectures` `completed`, active exam only |
| Size | 25–30; exam week 25–30 or 32–35 if asked |
| Slices | core ≈85%, about 1 min, lecture-only; board ≈15% (2–3 in exam week), about 2 min, † for outside material |
| Priority | confident misses → missed while learning (≤30–40% together) → other misses and shaky → coverage (≥2 per lecture) → mastered |
| Pharm | minimum 4–5 only if `pharmHeavy` |
| Repeats | none in 7 days; returning concepts get a new angle |
| Save | `questions/*` + `drills/{date}` + `tasks/drill-{date}`; never edit lectures or attempts |
| Message | ≤8 lines, points to Today's drill |

## Common mistakes
- Writing every question as a 2–3 minute vignette. Day to day, she needs about a minute per question; the board slice is where the long ones go.
- Protecting pharmacology on an exam that isn't pharm-heavy.
- Letting missed-while-learning items fill half the drill. Cap them at 30–40%.
- Skipping `approach` and `sim`. She's a visual learner; the answer screen draws them only if they're saved.
- Putting the deciding clue and REMEMBER rule only in the chat message. The dashboard shows only what's saved in the question's fields.
- Building an HTML file or a chat quiz. The dashboard is where she answers, and it's where results come from tomorrow.
- Counting a lecture as eligible because its slides were uploaded or the video was watched.
