---
name: "exam-results"
description: "Use when the student uploads an exam score report (ExamSoft \"Strengths and Improvement Opportunities\" / ExamTakerAnswerReport, or a similar per-category score report) or asks to add exam results, see her progress across exams, or find her weak disciplines or objectives."
---

# Exam Results (track her real exam performance)

Her school's score reports say how she did against the class, by discipline, by professor, by lecture modality and by every official objective. Save each one to the dashboard database. The **Exam results** tab draws the trend, and the daily drill and week planning use her weak spots.

## 0. Read first
- `student-profile.md` (board target, dashboard link) and `course-map.md` (exams, dates, lectures and their objectives).
- The dashboard database: `examResults/*` (to skip or update a report already added), `lectures/*` (objectives, for matching).

## 1. Read the report
For an ExamSoft report, take:
- **Header:** exam name ("CARDIO Exam II"), date, number of questions, her score (% and correct/total), class mean, median and standard deviation.
- **Every category row:** name, the path in parentheses under it, her %, the class average %, correct/total. Group rows by the first part of the path:
  - `Modality` → `modality` (Asynchronous = recorded/online lectures, Synchronous = live)
  - `Disciplines` → `disciplines` (drop the number prefix: "001-Anatomy" → "Anatomy")
  - `Faculty Creator` → `faculty` (drop " - Science")
  - `…Objectives` with a name that is a **lecture** (e.g. "LASTNAME - YEAR 1 - CARDIO - Heart Failure") → `lectures`
  - `…Objectives` with a name that is an **objective sentence** → `objectives`; the path's professor ("LASTNAME - YEAR 1 - CARDIO - …") goes in `prof`
  - `Course` → skip (it repeats the total)
- Copy objective text **verbatim**, numbering included ("3. Explain how…"). Paths are often cut off ("…"): never guess the missing part.
- Other report formats: map them to the same fields; leave out what the report doesn't have.

The report has no per-question answers. Don't invent which questions she missed.

## 2. Status for each row (the report's own rule)
- **doing well**: above the class average **and** above 70%
- **needs improvement**: below 50%, **or** 20 or more points below the class average
- **needs review**: everything else (50–70% above average, or above 70% but below average)

Also save `n` (questions in that row). **A row with 1–2 questions is thin evidence**: in the summary call it "missed the one question on …", never "weak at …". Call something a weakness only when it holds across ≥3 questions, or shows up on more than one exam.

## 3. Match objectives to lectures
For each objective, find its lecture by matching the text to `lectures/*` objectives, then to the course map's lectures for that exam (same professor, same topic). Save `lecture` (its title, or the course-map file name if there's no title) and `lectureId` (only if a `lectures/*` doc exists) when the match is exact or near-exact (`match:'exact'`); when it's only by professor and topic, `match:'likely'`; otherwise leave them out. Never force a match.

## 4. Save (artifact data tool)
`examResults/{COURSE}-{EXAM}` (e.g. `CARDIO-Exam-II`). If it exists, replace it and say so.
```json
{"course":"CARDIO","exam":"Exam II","title":"CARDIO Exam II","date":"2030-01-15","questions":50,
 "score":80,"correct":40,"classAvg":75,"median":38,"sd":7,"source":"ScoreReport.pdf",
 "modality":[{"name":"Asynchronous","mine":80,"avg":75,"c":20,"n":25,"status":"doing well"}],
 "disciplines":[{"name":"Physiology","mine":75,"avg":70,"c":15,"n":20,"status":"doing well"}],
 "faculty":[{"name":"Lastname, First","mine":50,"avg":60,"c":2,"n":4,"status":"needs review"}],
 "lectures":[],
 "objectives":[{"text":"Describe the example objective, copied verbatim…","prof":"LASTNAME",
   "mine":0,"avg":70,"c":0,"n":1,"status":"needs improvement","lecture":"S04: Heart Failure","lectureId":"S04","match":"likely"}],
 "addedAt":"2030-01-20"}
```
Numbers are numbers (no `%`); `date` is YYYY-MM-DD.

## 5. Tell her (at most 8 lines)
- Score vs. class: "80% (40/50), class average 75%: 5 points above."
- Trend, if there are earlier exams: the last 3–4 scores and the gap to the class each time.
- Strongest and weakest discipline (only rows with ≥3 questions), and modality if one is 10+ points lower.
- Up to 3 objectives that need improvement, with their lecture when matched, marked "(1 question)" when n = 1; then "and N more on the Exam results tab".
- "Saved. See the Exam results tab on your dashboard."

## 6. How the other skills use it
- **Daily drill**: the board-style slice leans toward her weakest disciplines across exams (≥3 questions, below class average or under 70%).
- **Board review list**: objectives with `needs improvement` on a finished exam are listed on the Exam results tab as "For board review". After the block ends, the drill can pull 1–2 board-style questions a day from them.
- **Plan my week**: mention one weak discipline or modality to watch for the next exam.

## 7. "How am I doing?" (no new report)
Read all `examResults/*`, sorted by date. Give: score and gap to class over time, disciplines that were weak on more than one exam, modality pattern, and the board-review count. Point to the Exam results tab.

## Quick reference
| Step | Rule |
|---|---|
| Rows | Modality, Disciplines, Faculty, lecture-level Objectives, objective sentences; skip Course |
| Status | well: > avg and > 70 · improve: < 50 or ≥ 20 below avg · review: the rest |
| Thin evidence | n ≤ 2 → "the one question on …", not "weak at" |
| Matching | exact / likely / none; never forced |
| Save | `examResults/{COURSE}-{EXAM}`, numbers as numbers |
| Message | ≤ 8 lines, points to the Exam results tab |

## Common mistakes
- Calling her weak at an objective she missed one question on.
- Guessing the cut-off part of a path ("LASTNAME - YEAR 1 - CARDIO.../") or forcing a lecture match.
- Claiming to know which questions she got wrong. The report only has category totals.
- Saving percentages as strings ("75.00%"); the dashboard can't chart them.
- Adding the same exam twice instead of replacing it.
