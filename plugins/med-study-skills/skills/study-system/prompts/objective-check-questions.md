# Brief: objective-check questions (right after reading each guide section)

_Sub-agent brief for `exam-review-guide` / `block-dashboard`. Fill in the `{…}` parts._

The student studies each lecture as: read the guide section → do that lecture's objective checks right away → Anki. Professor practice questions are saved for quiz prep. Exam: {EXAM NAME}, {DATE}.

## Sources (in `{WORKDIR}`)
- `content/S##.json` (source of truth): `objectives` (verbatim), `said` (exam signals with times: "know this", "tested", "not tested"), blocks/tables with slide cites, `disagree` resolutions. Slide text `sl/<DECK>.txt`, images `sl/<DECK>/s-NNN.jpg`.
- Questions already in the bank for these lectures (avoid repeating a stem; a new angle is fine): `{EXISTING QUESTION FILES}`.

## Per session
- For EACH objective: 2–3 questions that test exactly that objective (application, not recalling the objective's wording).
- For EACH "said" signal that something is tested or important: 1–2 questions (merge with an objective when they overlap). Skip anything the lecturer said is NOT tested (if the lecturer says "don't worry about pathogen-specific factors", test categories, not single-organism lists).
- HARD CAP 20 per session, usually 10–18; short sessions fewer. Cover every objective at least twice before adding signal questions.
- Style: NBME single best answer, 5 options A–E, clinical vignette when natural, otherwise a crisp mechanism or compare question; same-category distractors; no all/none of the above; keys spread across A–E; plain language; no em dashes. Keep content at a clinical/educational level (organism, disease, mechanism class, drug, marker), never lab-procedure detail about toxins or culturing.
- `obj` = the objective (shortened if long) or "Signal: <short>".

## Output: `{WORKDIR}/oc/<S##>.json` (one list per session), saved as you go
```json
{"session":"S12","topic":"<that session's topic name, reused exactly>","obj":"Describe and apply Koch's postulates","stem":"...","opts":["5 options"],"ans":"C",
 "why":{"A":"Wrong. ... (S12 12)","B":"...","C":"Correct. ... (S12 14)","D":"...","E":"..."},"exp":"2-3 sentence rule","hint":"short nudge, no leak","ref":"S12 slides 12-14","img":null}
```
Validate each file:
`python3 -c "import json,sys;d=json.load(open(sys.argv[1]));assert len(d)<=20 and all(len(q['opts'])==5 and q['ans'] in 'ABCDE' and all(q['why'][k].startswith('Correct' if k==q['ans'] else 'Wrong') for k in 'ABCDE') for q in d);print(len(d))" FILE`
Re-read every question as a strict exam writer: exactly one defensible answer, key matches `why`.

Final reply under 60 words: count per session, objectives per session, anything you couldn't test.
