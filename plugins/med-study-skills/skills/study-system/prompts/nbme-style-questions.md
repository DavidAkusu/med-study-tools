# Brief: NBME-style dashboard questions (including picture questions)

_Sub-agent brief for `exam-review-guide` / `block-dashboard`. Fill in the `{…}` parts. Use for lectures with no or thin professor practice questions._

Exam: {EXAM NAME}, {DATE}. Write NBME-style questions for the assigned sessions so that EVERY objective and every lecturer exam signal is tested.

## Sources (in `{WORKDIR}`)
- Guide content per session (source of truth; every fact must be supported here or on the slides): `content/S##.json` (objectives, said-out-loud signals, blocks with slide cites, tables, disagree/unverified notes; respect "not tested" calls and the disagree resolutions).
- Slides: text `sl/<DECK>.txt`, images `sl/<DECK>/s-NNN.jpg`, contact sheets `sheets/<DECK>_<n>.jpg`.
- Already in the bank for this content (don't copy a stem; new angles fine): `{EXISTING QUESTION LIST}`.

## Per session
- 1–2 questions per objective + 1 per said-out-loud signal (merge overlaps), ~10–16 per session (case sessions ~8).
- Mix: vignettes (presentation → diagnosis / organism / next step / drug / mechanism), mechanism questions, lab-ID decisions, drug MOA / adverse effect / resistance, neoplasm marker / genetics / morphology.
- **Picture questions** (~25% for image-rich sessions: smears, histology, gross or clinical photos, plates, imaging): crop the picture from the slide image and mask any label that gives the answer. `img`: `{"deck":"S50","slide":23,"box":[x0,y0,x1,y1],"masks":[[...]]}` in pixels of `sl/<deck>/s-NNN.jpg` (omit `box` for the whole slide). Render each crop and LOOK (recognizable, no giveaway text, ≥300 px wide).
- NBME rules: 5 options A–E, one best answer, same-category distractors, no all/none of the above, nothing that gives the answer away, plain language, no em dashes, keys spread across A–E.

## Output: a JSON list at `{OUTPUT PATH}`
```json
{"session":"S50","topic":"<exact topic from the list below>","obj":"short objective or 'Signal: ...'","stem":"...","opts":["5 options"],"ans":"C",
 "why":{"A":"Wrong. ... (S50 12)","B":"...","C":"Correct. ... (S50 14)","D":"...","E":"..."},"exp":"2-3 sentence rule","hint":"short nudge, no leak","ref":"S50 slides 12-14","img":null}
```
Topics (use exactly): {TOPIC LIST}.

## Check
Re-read each question as a strict exam writer (exactly one defensible answer; key matches `why`). Validate:
`python3 -c "import json,sys;d=json.load(open(sys.argv[1]));assert all(len(q['opts'])==5 and q['ans'] in 'ABCDE' and all(q['why'][k].startswith('Correct' if k==q['ans'] else 'Wrong') for k in 'ABCDE') for q in d);print(len(d))" FILE`
Save as you go. Final reply under 60 words: count per session, picture count, anything you couldn't test.
