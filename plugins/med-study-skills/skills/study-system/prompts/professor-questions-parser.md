# Brief: professor practice questions → dashboard JSON

_Sub-agent brief for `exam-review-guide` / `block-dashboard`. Fill in the `{…}` parts._

Turn the course's faculty practice questions into dashboard questions. Course: {COURSE}. Exam: {EXAM NAME}, {DATE} ({FORMAT, e.g. "45 Qs: 20 NBME-style + 25 faculty-written"}).

## Sources (in `{WORKDIR}`)
- The practice-question PDF(s): `{PQ PDF PATH}` ({N} questions). If the text was pre-split (`{RAW JSON}`), treat the split as rough: always check against the PDF text and page images (pymupdf; render pages at ~110 dpi and LOOK at any page with a table, graph or chart).
- Problem-set / TBL decks, if any: `{DECK LIST}`. Include their multiple-choice or calculation problems; if a deck shows no answer, work it out, set `"keyed": false` and say "not keyed" in the note.
- The course's formula sheet or key-definitions file, if any (`{PATH}`): use it to check every calculation. Lecture slide text: `sl/S##.txt`.

## Rules
- Professor questions stay **verbatim** (stem and options; fix only line-break junk). Keep their option count and order. Open-ended calculation problems: turn into 5-option multiple choice with plausible numeric distractors (common mistakes: swapped cells, inverted ratio, wrong multiplier).
- **Answer key:** keys are often buried in rationales ("(Correct)", "Thus, D is correct", "The correct answer is B"). Read each one, then SOLVE every question yourself. When the rationale's letter disagrees with its own label, the math or the slides, set `ans` to the defensible answer and write an `errata` line ("Key says B, but its own rationale marks C correct; answered C"). Check every question, not just suspicious ones.
- **Figures/tables:** when a question needs one, crop it with pymupdf (`page.get_pixmap(clip=rect, dpi=150)`), save to `{WORKDIR}/pq/img/<id>.png`, LOOK at it, and list it in `img`. A readable plain-text table may go in `intro` as an HTML `<table>` instead.
- `why`: one line per option starting "Correct." or "Wrong." (shortened professor rationale); `exp`: 2–3 sentence rule; `hint`: short nudge, no leak. No em dashes.

## Output: `{WORKDIR}/pq/pq.json` (list), saved as you go
```json
{"id":"{COURSE}-PQ-2","src":"prof","num":2,"session":"S15","topic":"<one of: {TOPIC LIST}>","stem":"...","intro":"","opts":["..."],"ans":"C","keyed":true,
 "why":{"A":"Wrong. ...","B":"...","C":"Correct. ..."},"exp":"...","hint":"...","errata":"","img":[],"ref":"S15 slides 20-22"}
```
Problem-set questions: IDs `{COURSE}-TBL-S08-1` …, `src` "tbl" (add a matching Source button on the dashboard).
Validate: every question has `len(opts) == len(why)`, `ans` among its letters, `why[ans]` starts "Correct".

Final reply under 80 words: counts (professor / problem set), answer-key fixes (question numbers), questions with figures, anything unreadable.
