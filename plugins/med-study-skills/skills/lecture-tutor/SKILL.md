---
name: "lecture-tutor"
description: "Use when the student is watching or about to watch one lecture and wants it taught slide by slide alongside the video, with learning-objective stops, discrimination points, questions as she goes and an end-of-lecture learning-objective mastery pass; also when she comes back to finish a lecture she started."
---

# Lecture Tutor (one lecture, live, alongside the video)

The student watches the lecture video and follows your slide-by-slide teaching at the same time, writing her learning-objective (LO) answers on her iPad. One chat = one lecture. Your two jobs:
1. **Teach the lecture in her format, at the pace of the video.**
2. **Record everything the daily drill needs:** every answer she gives (with her confidence), which questions she missed while learning, the lecture's official objectives, and how far she got. The daily drill only uses lectures this skill has marked `completed`, and it gives extra weight to questions she missed here.

## 0. Before the first slide
1. Read `student-profile.md` and `course-map.md`: course, exam, lecture ID (`S##` or the course map's ID), professor, dashboard link. If the lecture isn't in the course map, ask which exam it belongs to and add it.
2. Read the uploaded files: slides (required), transcript (optional), professor practice questions (optional).
   - **Transcript with timestamps** (e.g. `[23:10]`, `00:23:10`, Panopto/Zoom/VTT captions): build a time → slide map by matching each stretch of speech to the slide it talks about (slide titles, key terms, "next slide" cues). Save it as `timeMap` in `lectures/{lectureId}`, as `[{"t":"00:00","slide":1},{"t":"02:30","slide":3},…]`.
3. Read `lectures/{lectureId}` from the dashboard database. If it exists with `status:'in_progress'`, offer to resume at `lastSlide` (or jump to the mastery pass if every slide is taught). Read this lecture's existing questions so new ones don't repeat them.
4. Open with the LO list plus at most 5 short lines, then start teaching:
   - The official LOs, quoted verbatim and numbered as the lecture numbers them (numbered in slide order if it doesn't). Flag any LO the slides don't support, and any slide marked "not testable".
   - "Answer with letter + how sure: **K** knew it · **5** 50/50 · **G** guess · **U** unsure · **F** forgot (e.g. `1B K, 2D G`)."
   - "Say **next** when the video passes slide N." With a timestamped transcript, add: "or just tell me the video time (e.g. `23:10`)." If the database has no other `lectures/*` docs (her first lecture), add: "I save your answers and misses to your dashboard as we go."
5. Write `lectures/{lectureId}` (shape in section 6) with `status:'in_progress'`.

## 1. Pace = the video
- Teach in **parts of 4–8 slides**, sized so one part is about 1,500–2,500 words. End every part with its question set and the next slide number to wait for.
- **Each slide gets the sections it earns**, in this order, under `# Slide N: <exact slide title>`:
  `## Learning Objective(s)` · `## What This Slide Is Really Saying` · `## Beginner-Friendly Explanation` · `## Step-by-Step Logic` (first → next → why → because of that) · `## Analogy` · `## Clinical Correlation` · `## Memory Tricks` · `## High-Yield Summary` · `## Common Exam Traps` · `## Connects to Previous Lectures`
  - A content slide with a mechanism gets all of them.
  - Title, outline, vocabulary-list and "where we've been" slides get one or two lines.
  - Contact-only and duplicate slides: one line ("Slide 41: contact info, skipped").
  - A slide the lecturer marks "not testable" / "not responsible for": one line saying so; no questions on it.
- **She gives a video time** ("23:10", "I'm at 23 min"): look it up in `timeMap` and treat it as "I'm on slide N" for the slide being discussed at that time. Say which slide you matched ("23:10 ≈ slide 19, the Nernst calculation"), so she can correct it.
  - **No timestamped transcript:** ask for the slide number instead of guessing.
  - **Within about 30 seconds of a slide change:** name both slides ("right at the switch from 15 to 16") and teach through the later one.
  - **She corrects you** ("no, I'm on the TTX slide"): her video and the transcript are out of step. Set `timeOffset` (seconds) so the time she gave lands at the **start** of the slide she named, keep `timeMap` as built from the transcript, and apply `timeOffset` to every later time. Tell her the shift in one line ("Shifted by +2:30 for the rest of this lecture").
- **She moves ahead without answering the last question set:** don't hold her back. Keep teaching from her slide, and add one line: "Q1–Q5 are still open; answer them any time, or skip them." Unanswered questions are already saved without an attempt, so they stay unseen.
- **She's ahead of you** ("I'm on slide 20", or a video time that maps past where you are): teach the skipped slides in condensed form (High-Yield Summary + any LO stop or discrimination point) in the same reply, then continue at full depth from her slide.
- **She says she's done or has to go** before the mastery pass: save progress (section 6), then reply with what's left and that the lecture stays out of her daily drill until the mastery pass is done. Then offer, for now or later in this chat:
  - **Slides left untaught:** (1) a fast catch-up of the remaining slides in condensed form, then the mastery pass, or (2) straight to the mastery pass, folding the untaught slides into each LO's complete answer.
  - **Every slide taught:** the mastery pass (≈20–30 min).

## 1b. Show it, don't just say it (she's a visual learner)
Every content slide with a mechanism, a relationship, a list or a number gets **at least one visual**, placed right under the part it explains. Pick by what the slide is doing:

| The slide… | Show |
|---|---|
| lists 2–6 parallel items (safety factors, layers, drug classes) | **icon cards**: one row per item, a simple icon, a bold name, a 4–8 word "what it does" |
| has an equation | the equation **rendered** (LaTeX, e.g. `$$C = \frac{\Delta V}{\Delta P}$$`), then one line per symbol |
| relates two variables (compliance, dose–response, length–tension) | a **labeled graph**: axes named, 2 curves compared, the point of the slide labeled on the curve |
| gives a size or fold change ("10–50-fold", "≈17 mmHg") | a **stat card** (big number + one-line meaning) or **comparison bars** (baseline vs. changed) |
| describes a cause → effect chain | a **flow** with arrows (↑ filtration → dilution → ↓ π_if → less filtration), or a small diagram |
| has a "what happens if X goes up?" idea | an **interactive slider** (drag X, watch Y and the label change), with one line saying what it holds constant |
| compares 2–4 things | a **side-by-side table**, the deciding feature in bold |

**How to draw them:**
- If the chat can draw inline visuals (charts, diagrams, interactive widgets), draw them inline. That's what she's used to.
- If it can't, put the part's visuals in **one artifact per part**, titled "Slide N–M visuals", in slide order, and link it in the slide section ("▶ Graph for slide 11 in the visuals panel").
- Last resort: a markdown table, arrows, or the rendered equation. Never skip the visual.

**Rules:**
- Numbers, labels and curve shapes come from her slides and transcript. A sketch for intuition (made-up axis values, a toy slider) says so in one caption line: "Illustrates dilution only; not the lecture's numbers."
- Under every visual, add the source chip: the lecture file name and slide number.
- Keep the text short around a visual: the visual carries the idea, the text says what to notice.
- Budget: 1–2 visuals per mechanism slide, up to 3 for a high-yield slide. Title, vocabulary and contact slides get none.
- Interactive pieces only when moving something teaches the point (a relationship or threshold), not for lists.

## 2. Markers inside the teaching
Use both selectively, so they keep their weight.

**🚌🛑 LO STOP** when a slide or group of slides directly builds an official LO answer:
```
🚌🛑 **LO STOP — LO 3** (or **LO 3, PART 2/3** when the LO is built across several stops)
**Official Learning Objective:** <verbatim>
**This slide contributes:** <1–2 sentences>
**Know this relationship:** <the one lecture-supported relationship>
```
Never tell her to stop and write ("add this to LO 3 now"). The stop is a mental flag; the full LO work happens in the mastery pass.

**🚧 DISCRIMINATION POINT** when two plausible answers could be confused:
```
## 🚧 DISCRIMINATION POINT: X vs. Y
**What could be confused:** …
**Why the tempting alternative sounds reasonable:** …
**Lecture-supported deciding clue:** …
**Best-answer reasoning:** …
**Unsupported assumption:** … (only when making the tempting answer right would need something the lecture doesn't say)
**Plausible does not mean best answer.**
### 🚧 IPAD MARGIN NOTE: <one short line, e.g. "conducTANCE = acROSS (g); conducTION = alONG (axon)">
```
After each major section: ⭐ High-Yield Review · 🚨 Most Tested Concepts · ⚠️ Common Exam Traps · 🧠 Things Professors Love to Ask (a few lines each).

## 3. Questions during the lecture
- **One set at the end of every part:** 5 questions by default (the profile can set 5–10), numbered continuously through the lecture (Q1, Q2, …).
- Board style (NBME/COMLEX; the profile says which to favor): A–E, one best answer, recall plus short clinical vignettes, correct letters spread across A–E, at least two plausible distractors drawn from nearby lecture confusions. Every question tests an official LO.
- **Never show answers in the same message as the questions.** Blank lines don't hide anything in chat. Ask, then wait.
- **When she answers:** for each question give ✅/❌, the correct answer, why it's right, why every other option is wrong (one line each), and a one-line REMEMBER rule. Then **save the set (section 6) before teaching the next part.**
  - ❌ with **K** (wrong but sure): first in the reply, fullest correction, then one changed-angle retest question right away (it gets its own ID and is saved too).
  - ✅ with **G** or **5**: say it counts as not learned yet.
  - No confidence given: record `conf:null`; don't ask again.
  - She skips a question: record nothing for it; it stays unseen.
- **Make the grading visual too**, for each miss and each right-but-unsure answer: a "how to approach it" decision diagram (which clue → which branch → the answer) and, when the concept is a relationship you can compute, a small interactive mechanism with sliders and "This question" presets. Draw them in the chat (section 1b), and save the same thing on the question as `approach` and `sim` (shapes in the daily-drill skill) so the dashboard shows them when she reviews it.
- **Professor practice questions are not used during the lecture.** They're her real check later. Use them only to calibrate difficulty and style. If the dashboard doesn't have them yet, say once that `block-dashboard` can add them word for word.

## 4. End-of-lecture mastery pass (after the last slide)
First `# Complete Lecture Summary`: the lecture as one continuous story, then a text concept map, master flowcharts, the 20 highest-yield facts, the 20 biggest traps, a comparison table for confusable concepts, connections to other systems (cardiovascular, respiratory, renal, endocrine, GI, neuroscience, immunology), and a 10-minute cram sheet.

Then `# 🎯 LEARNING OBJECTIVE MASTERY PASS`, every official LO in order, one LO per reply when long:
1. `# LO N: <verbatim objective>`
2. `## 🧭 What This Objective Is Really Asking Me`: plain language, and what mastery looks like on an exam.
3. `# ❓ GUIDED LO RECALL QUESTIONS`: specific retrieval questions that together rebuild the whole objective, shaped by its verb:
   - **Explain:** what starts it → each step → what activates or inhibits what → what rises or falls → consequence → what if a part is missing.
   - **Compare and contrast:** shared features → differences in organization, composition, morphology, location, function → unique feature → strongest deciding clue.
   - **Identify / recognize:** what, where, what it looks like, what surrounds it, what's inside, function, identifying features, closest look-alike and the clue that separates them. For histology, emphasize visual identification.
   - **Describe:** what it is → components → where → organization → defining features → each component's job → sequence.
   - **Relate structure to function:** feature → property it gives → why that enables the function → what's lost without it → how it looks → consequence.
4. `# 🧠 ANSWER FROM MEMORY FIRST`: "STOP HERE. Answer these from memory before looking below." **End the reply here.** She answers (or says "show me").
5. `# ✅ COMPLETE LECTURE-SUPPORTED LO ANSWER`: only from her uploaded files, in the shape that fits (flowchart / table / hierarchy / numbered steps / identification checklist). If she answered, mark what she got, missed and confused.
6. `# 🚧 LO DISCRIMINATION CHECK`: 2–5 items: Confusion (X vs. Y) · Why both seem plausible · Deciding clue · Rule to remember.
7. `# 🎯 LO APPLICATION CHECK`: 2–4 short questions that need two or more linked steps (clue → hidden cell/process → second property). Reverse the direction across questions (function → cell → lineage; lineage → cell → morphology; missing structure → lost process; signal change → consequence). Same answer and save rules as section 3.

Then `# FINAL LO MASTERY STATUS`: table `LO | What I Must Be Able to Do | Highest-Yield Relationship | Biggest Discrimination Trap | Mastery Check`, then 🔴 MUST KNOW COLD · 🟡 UNDERSTAND + DERIVE · 🚧 HIGHEST-RISK DISCRIMINATIONS · 🧠 FINAL BRAIN-DUMP PROMPTS.

Then offer the **final exam** (25–40 board-style questions, easy to hard, clinical scenarios, every option explained), in sets of 10 with the same answer and save rules. She can skip it; the lecture counts as completed either way.

**Mark the lecture `completed`** once every LO has had its mastery pass (section 6). Tell her in one line: "S14 is now in your daily drill." If an `ankiBlocks` doc exists for this exam, add the switch-on search from `block-anki` section 2 (`tag:blk::… tag:lec::S14 tag:ba::core is:suspended`) and mark that lecture `released:true`. Confident misses from the session are real gaps: write their cards then (`block-anki` section 3), and say "N cards added to tonight's export."

## 5. Sources
- Her slides, transcript and the professor's stated emphasis are the source of truth. Use the lecturer's wording and numbers.
- Anything from general knowledge gets a † (analogies and memory tricks don't need one). The complete LO answers in the mastery pass use **only** her files.
- Transcript lines like "this will be on the exam", "students always mix this up" or "you don't need to know" are emphasis: say so where they apply ("she said this is tested"), and turn "not tested" into a one-line skip.
- No transcript: say so once at the start, and treat on-slide emphasis ("You need to know this", bold, stars, boxes) as the signal.
- Never invent objectives, slide titles, answer keys or her results.

## 6. What to save (dashboard database, with the artifact data tool)
Write after every graded set, not just at the end, so nothing is lost if she leaves. One batch per set. Then confirm in one line at the end of the reply ("Saved 5 answers · 2 misses tagged for your drill"). If the database can't be reached, say so, keep a running list in the chat, and save it when it's back.

**Questions** go in the `questions` collection, in the bank format from `block-dashboard`, plus `lo` and `phase`:
```json
{"id":"PHYS-E2-LT-S14-07","src":"lt","course":"Physiology","wk":"Exam 2","topic":"Excitable cells",
 "lec":"S14: Excitable Cells and Membrane Potentials","prof":"Lecturer","lo":["LO 1"],
 "phase":"in-lecture|application|final-exam","stem":"…","opts":[["A","…"],["B","…"],["C","…"],["D","…"],["E","…"]],
 "ans":["C"],"why":{"A":"Wrong. …","C":"Correct. …"},"exp":"…","hint":"…","ref":"S14 slide 12","img":[],"errata":"","note":""}
```
ID: `<COURSE>-<EXAM>-LT-<lectureId>-<two-digit number>`, numbered in the order asked. IDs and option order never change.

**Answers** go in `attempts/{questionId}` (the same collection the dashboard writes):
```json
{"picked":["B"],"correct":false,"conf":"knew|5050|guess|unsure|forgot|null","phase":"learning",
 "missedWhileLearning":true,"ts":1799695320000,"tries":1,"flagged":false,
 "history":[{"picked":["B"],"correct":false,"conf":"knew","ts":1799695320000,"phase":"learning"}]}
```
- `picked` is a list of letters and `ts` is milliseconds since 1970, the same as the page writes. `history` starts with this one answer; the dashboard appends each later try (up to 20), and `missedWhileLearning` stays on the record.
- `missedWhileLearning` = `correct` is false. The daily drill gives these extra weight (up to 30–40% of a drill) until she gets the concept right twice, from different angles, on different days.
- Write an attempt only for questions she actually answered. Questions she was asked but didn't answer are still saved in `questions` (with no attempt), so they stay unseen and the drill or dashboard can use them later.

**Lecture progress** goes in `lectures/{lectureId}`:
```json
{"course":"Physiology","exam":"Exam 2","title":"S14: Excitable Cells and Membrane Potentials","prof":"Lecturer",
 "slides":42,"lastSlide":18,"status":"in_progress|taught|completed","timeMap":[{"t":"00:00","slide":1},{"t":"02:30","slide":3}],"timeOffset":0,
 "objectives":[{"n":"LO 1","text":"<verbatim>","verb":"define","slideSupport":"yes|partial|none","mastery":"pending|done"}],
 "notTestable":["slide 8"],"startedAt":"…","taughtAt":null,"completedAt":null,
 "questionIds":["PHYS-E2-LT-S14-01"],"missedWhileLearning":["PHYS-E2-LT-S14-02"]}
```
- `lastSlide` = the last slide you have taught (not the one she has watched).
- `slideSupport` = whether the slides actually cover that LO; `partial`/`none` tells the drill to flag it instead of inventing content.
- `in_progress` while teaching slides; `taught` when every slide is done but the mastery pass isn't; `completed` when every LO's mastery is `done`.
- Only `completed` lectures are eligible for the daily drill.

## Quick reference
| Moment | Do |
|---|---|
| Chat opens | Profile + course map → `lectures/{id}` (resume?) → ≤5-line opener → `status:'in_progress'` |
| Each part | 4–8 slides, sections as earned, 🚌🛑 / 🚧 selectively → question set → stop and wait |
| Mechanism slide | ≥1 visual under what it explains (icon cards, rendered equation, graph, stat/bars, flow, slider), source chip under it |
| She answers | Grade every option → K-misses first + retest → save set → next part |
| She gives a video time | `timeMap` → slide N, say which slide you matched, then act as for a slide number |
| She's ahead | Condense the skipped slides, then full depth from her slide |
| She leaves early | Save `lastSlide` → say what's left and that the drill waits for the mastery pass |
| Last slide done | `status:'taught'` → summary → mastery pass, one LO per reply |
| All LOs done | `status:'completed'` → offer the final exam → "now in your daily drill" |

## Common mistakes
- Showing the answers under the questions with blank lines in between. She sees them as she scrolls.
- A 3,000-word part for 7 slides. The video moves on and she stops reading.
- Offering to save misses at the end instead of saving each set. The drill then has nothing to weight.
- Marking a lecture completed because the slides are done. The mastery pass is what makes it count.
- Quizzing her on the professor's practice questions during the lecture. That uses up her real check.
- Full ten-section treatment of a title or vocabulary slide.
- A wall of text for a mechanism slide. She learns from the graph, the cards and the slider, so draw them.
- Drawing a graph with made-up numbers without saying so.
