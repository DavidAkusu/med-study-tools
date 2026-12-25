# Brief: write review-guide sections (content JSON)

_Sub-agent brief for `exam-review-guide`. Fill in the `{…}` parts before sending. One agent per 2–7 lectures, 2–3 agents at a time._

The student reads this guide {INSTEAD OF | alongside} lecture, so each section must {stand in for the lecture | cover every testable point}: every testable point, in the lecturer's framing, with the slide picture next to each bullet. Exam: {EXAM NAME}, {DATE}, covering {WEEKS/SESSIONS}. Write one JSON file per assigned section.

## Sources (in `{WORKDIR}`)
- Slide text per deck, one block per slide: `sl/<DECK>.txt` (`=== S12 slide 4 (pdf p.2) ===`). Slide images: `sl/<DECK>/s-NNN.jpg`; numbered contact sheets: `sheets/<DECK>_<n>.jpg`. LOOK at the sheets and every picture/diagram/table slide before writing; image-heavy slides have little text.
- Transcripts (auto-captions, garbled medical words, `[mm:00]` markers): `tx/S##__*.txt`, if any. Use them for the "said" box: exam signals ("know this", "won't test", "not responsible"), clarifications, mnemonics, corrections. Cite as "S12 14:00". If something is NOT tested, say so in the bullet ("not tested per lecturer") instead of dropping it.
- Decks for this job: {LIST: SID · title · lecturer · notes, e.g. "one deck covers S43, S48, S49; transcripts tell which slides each session covered"}.
- Emphasis markers for this course (from `course-map.md`): {MARKERS}. Say which you found.

## Output: `{WORKDIR}/content/<SID>.json`
```json
{"sid": "S12", "deck": "S12", "kind": "micro|pharm|path|anat|physio|case",
 "title": "S12: Streptococci", "meta": "Lecturer · 68 slides · transcript 52 min",
 "objectives": ["verbatim from the objectives slide"],
 "terms": [["Beta-hemolysis", "complete lysis of RBCs: clear zone on blood agar"]],
 "dontconfuse": ["**Bacitracin** (GAS sensitive) vs **optochin** (S. pneumoniae sensitive)"],
 "big": "2-3 sentences: what the lecture is really about and how the pieces connect.",
 "eli5": [["M protein", "same idea in very plain words, no new facts"]],
 "said": [["Know which strep is bacitracin sensitive; called a classic exam question", "S12 23:00"]],
 "blocks": [
   {"h": "Group A strep: virulence factors", "hy": true, "gap": false,
    "rows": [
      {"b": ["**M protein**: antiphagocytic, the main virulence factor (S12 14)"], "slide": 14},
      {"b": ["standalone bullet with no picture"], "slide": null}]}],
 "tables": [{"after": 0, "title": "Compare: GAS vs GBS vs S. pneumoniae", "cols": ["Organism", "Hemolysis", "Key test", "Virulence", "Disease"],
             "rows": [["S. pyogenes", "beta", "bacitracin S, PYR+", "M protein", "pharyngitis, impetigo, RF, PSGN"]], "hl": [0],
             "note": "one line under the table", "slides": [12, 20]}],
 "maps": [{"title": "GAS: throat to complications", "why": "what question this map answers",
           "mermaid": "flowchart TD\n A[\"S. pyogenes pharyngitis\"]:::path --> B[...]:::effect", "notes": ["2-4 takeaways"]}],
 "objmap": [["objective", "block title(s) where covered", "-"]],
 "mnemonics": [["mnemonic", "what it encodes"]],
 "disagree": ["slide X says A, transcript says B: go with ..."],
 "unverified": ["unreadable or conflicting items: keep them in the guide and list here"]}
```

## Rules
- **Blocks follow lecture order** (usually 6–14 per lecture). Bullets short, dense, standalone (name the entity), slide cite at the end `(S12 14)`, ranges `(S12 14-16)`. Bold the key term. ⚡ for high-yield (emphasized, objectives, repeated, said to be tested).
- **Picture per bullet:** give each row the slide whose picture best shows it; consecutive rows can share one. `null` for text-only content. Prefer diagrams, tables, micrographs, photos, flow charts. Never invent slide numbers: check the sheets.
- **Every testable fact on the slides appears**, in the lecturer's numbers and words (micro: morphology/stain, ID tests, virulence, transmission, disease, diagnosis, treatment; pharm: class, MOA, spectrum, use, adverse effects, resistance, interactions; path: cell of origin, markers/genetics, morphology words, labs, epidemiology, prognosis, presentation; anatomy: course, branches, innervation, supply, lesions).
- **Compare tables** whenever 2+ look-alikes appear; columns by discipline, only what the sources support. `after` = index of the block it summarizes; `hl` = "know cold" rows. 2–6 per lecture.
- **Maps:** 1–3 Mermaid flowcharts per lecture (pathogenesis steps, ID trees, drug → target → effect → resistance, cell lineage → neoplasm). ≤20 nodes, labels ≤6 words, quote labels with special characters. Render and look at each; fix crossings and very wide shapes.
- **Objectives map:** every objective → where covered → "-" (practice questions are added later). Every objective maps to real content.
- **Reverse audit:** walk the slides again: "if the student read only this section, what testable point could still surprise them?" Add gaps as blocks with `"gap": true`. Then the high-risk check (increased/decreased, gram +/-, CD markers, translocations, drug names, numbers).
- Facts from the student's slides and transcripts only; general knowledge only to clarify, marked †. Plain student language, no em dashes.
- Validate each file against the schema (all keys present, every row has `b`, slide numbers exist). Save as you go.

Final reply under 80 words: blocks/tables/maps per section, emphasis markers found, anything odd (mislabeled deck, missing slides, unreadable pages).
