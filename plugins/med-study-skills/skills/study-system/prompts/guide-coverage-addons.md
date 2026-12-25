# Brief: add the coverage layer to review-guide sections

_Sub-agent brief for `exam-review-guide`. Fill in the `{…}` parts. Use when sections already exist and need the Big picture box, ELI5 lines, objectives map and gap checks._

Exam: {EXAM NAME}, {DATE}. The guide sections live in `{WORKDIR}/content/<SID>.json` (or the builder's module files: {PATHS}). Read the assigned sections FULLY before writing.

For each assigned section, add (or fill) these fields:
```json
{"big": "2-3 sentences: what this lecture is really about and how its pieces connect (plain words).",
 "eli5": [["<hardest concept>", "1-2 plain sentences, same idea, no new facts, not childish"]],
 "objmap": [["<objective exactly as in the section's objectives>", "<block title(s) that cover it>", "PQ n, m or -"]],
 "gaps": [{"h": "<heading>", "gap": true, "rows": [{"b": ["fact ... (S12 7)"], "slide": 7}]}]}
```

## How
1. **Objectives map:** one row per objective, in order. "Where" = the exact block heading(s). PQs = professor practice questions that test it (from `{PQ JSON PATH}`, matched by lecture and stem). An objective with no real coverage gets a gap block, and the map points to it.
2. **Reverse audit:** go through the slides start to finish (`sl/<DECK>.txt`, images in `sl/<DECK>/`; LOOK at image-heavy slides): "if the student read only this section, what testable point could still surprise them?" (a highlighted/boxed/poll/objective point, a practice-question concept, a dropped table member). Add a gap block per real gap, cited like the section, ⚡ for emphasized, † for anything not in the student's files. Don't pad or repeat. Tables allowed.
3. **High-risk check** of the existing section: increased/decreased, activation/inhibition, deficiency/excess, class/type numbers, CD4/CD8, cytokine/receptor/enzyme/drug names, numbers, "except/not". Fix real errors in place with a minimal exact replacement and list them in your reply. Edit only your assigned sections.
4. No em dashes. Plain student language. Every fact cited.
5. Test-build the guide and look at 2–3 rendered pages of your sections to check the boxes render cleanly.

Final reply, short, per section: objectives mapped (n), objectives with no prior coverage, gap blocks added (topics), errors fixed.
