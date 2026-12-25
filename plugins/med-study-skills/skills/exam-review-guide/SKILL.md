---
name: "exam-review-guide"
description: "Use when the student gives lecture PDFs (or third-party PDFs like Bootcamp) for any course or exam and wants an all-in-one review guide: pictures beside every bullet, comparison tables, objectives map, and questions for the dashboard."
---

# Exam Review Guide (any course or block)

The student sends the source files for one exam: school lecture PDFs, and sometimes third-party PDFs (e.g. Bootcamp for anatomy), a lab guide, Anki decks, a study guide or practice questions. The workflow is the same for every course; only the table columns and emphasis markers change by discipline.

**Everything in one place:** every comparison table lives inside the guide, in the section it belongs to. No separate compare-and-contrast PDF.

## 0. Read the profile first
- **Study style:** reads guides *instead of* lectures → full guide that stands in for the lecture (all sections below). Watches lectures → shorter guide: objectives, terms, tables, objectives map and gap checks; pictures only for diagrams.
- **Look:** colors and fonts from the profile (same as the dashboard). If none, the cozy default with free Google Fonts. Never embed paid fonts.
- **Folders:** from `course-map.md` (default `<Block>/Lectures`, `Practice Qs`, `Review Guides`).

Deliverables (make only what the student asks for):
1. **The Review Guide PDF** (one per exam; combine regions or courses into parts if one exam covers several). Each lecture section has an objectives line, **Terms primer**, **Big picture** box (+ "Explain like I'm in 5th grade"), content blocks in the **picture-per-bullet layout**, **Comparison tables** right after the blocks they summarize, **On the cadaver** boxes (anatomy), gap-check blocks and an **Objectives map**. Plus clickable PDF bookmarks, a clickable contents page and a back-of-book index with clickable page numbers.
2. **Questions for the dashboard** (see below), handed to `block-dashboard`.
3. **Watch list** for third-party videos: use the `video-watch-list` skill.

## Getting the files
- Look in the course folder first (connected folder or computer link). Fall back to Downloads only if it's empty, and offer to move the files.
- Save the finished PDF to `Review Guides/` (and send it), replacing the old version under the same name. If a guide is too big to save (~30 MB+), shrink figures (max ~1000 px wide, JPEG quality ~62–70) and rebuild.
- Large PDFs may fail to copy over: run `pdftotext`/`pdftoppm` on the student's computer into a staging folder, bundle the small outputs, and copy that instead.
- Some PDFs have scrambled text (characters shifted by a fixed offset). Decode before reading and spot-check against the page image.

## Source of truth
- Build from the student's files, not generic textbook content. Use the lecturer's own wording, thresholds and numbers.
- Anything from general knowledge gets a small † and a footnote; list it in the source note.
- Correct misconceptions plainly. If a slide or answer key contradicts itself, follow the clearer slide and note it.
- Collect every disagreement between sources on a "Where the sources disagree" page that says what to do for the in-house exam.
- Unreadable or conflicting material is **unverified, not low-yield**: keep it, flag "confirm in lecture", list it in the source note.

### Multi-source courses (e.g. anatomy with a third-party text + in-house lectures + lab guide)
- Pick one source as the text spine (usually the more complete one) and layer the other on top with chips like **[In-house]** / **[Text only]**; facts tested by a professor question get **[Prof Qn]**.
- Pictures from the in-house slides first (they show what the professor tests), then the other source.
- Lab guide figures get extra weight: every numbered figure with its full key in a "Lab guide atlas", and an "On the cadaver" box at the end of each block that names 2+ keyed structures.
- If the in-house lectures aren't posted yet, build from what exists, say so on the cover, and add the in-house layer later.

## Picture-per-bullet layout
Many students learn by seeing the structure next to the words. Every content block (including gap checks) is laid out as rows:
- **Bullet text on the left, matching picture on the right** (text column + ~2.85 in image column, image max ~2 in tall, rows never split, dashed divider). Consecutive bullets matching the same page share one picture; bullets with no good match run full width; don't repeat a picture within a block unless for adjacent bullets.
- **Caption** every picture with source and page (e.g. "Lecture 5 p.18") so the student can open the full slide.
- **On the cadaver** box (anatomy): when a block names 2+ structures from one keyed lab-guide figure (ignore generic hits like liver/heart): the photo, "lab guide p.X", the matched key numbers and labels, and a link to the atlas.
- Text boxes (Big picture, Emphasized in lecture, Said out loud, Objectives map) stay text.
- **Matching pictures to bullets:**
  1. Render every page of every source (`pdftoppm -jpeg`, ~150 dpi slides, ~110 dpi text PDFs) plus `pdftotext -layout` per file (split pages on `\f`).
  2. **OCR image-labeled slides** (`tesseract <page>.jpg out --psm 11`): labels inside images aren't in the text layer.
  3. Drop unusable pages: title pages, objectives/outline/contents/knowledge-check/practice-question pages, and text-only pages (low colored + mid-tone pixel fraction).
  4. Score each page per bullet within that lecture's sources: idf-weighted term hits on lowercase text (bold terms ×3, bigrams ×2, words ×1, block heading ×1.5), +25 when the bullet cites that exact page, +6 for pictures already chosen in the block, ×1.1 for in-house, × a picture-content factor. Keep the best page above a threshold.
  5. Crop (remove headers/footers, trim margins), cap ~1000 px wide.
  6. Look at rendered pages from several sections and fix bad matches; ask the student to name any picture that doesn't fit.

## Comparison tables (inside the guide)
- Make a table whenever 2+ look-alikes or parallel items are compared (arteries and branches, nerves, hernias, organ classifications, hypersensitivity types, drug classes…). If bullets keep saying "vs" or list the same attributes for several items, it's a table. Start from study-guide bullets, objectives and classic look-alikes.
- Place each right after the block it summarizes (by term overlap, with manual fixes), titled "Compare: …", color-coded header, zebra rows, highlighted "know cold" rows, slide citations in cells, a note line, and up to 3 small pictures when the items look different.
- Wide tables (5+ columns) use a slightly smaller font; long tables may run across pages (rows never split).

## Detect the course's emphasis markers first
Look through the slides for what each lecturer uses, and say which markers you found:
- Badges like "high value" or "high yield", stars, colored boxes, bold red text, yellow highlights.
- Objectives slides; end-of-lecture study-guide or summary slides (treat a study guide as the blueprint: a table per bullet).
- In-class polls or active-learning questions (answer on the next slide, often boxed or circled), then rationale slides.
- Exclusions: "not assessed", "not responsible for", "won't be on the test", "details not for exam" → leave out, and say so.
- Pharm-style slides: mechanism / side effects / resistance per drug.
- Practice image/pin questions → radiology and image ID matter.
Find yellow highlights by counting pixels with R>220, G>220, B<90 per slide (subtract any badge's fixed count).
Record each course's markers in `course-map.md` so later guides start faster.

## Session titles and order
- Name every section `S##: Title` (colon after the two-digit session number). Contents, bookmarks, dividers and the question map use the same names. File names stay colon-free.
- Keep this year's lecture order (syllabus or deck order), never grouped by topic.

## Terms primer (top of every section)
8–15 key terms with one-line plain-English definitions in the lecturer's framing; word roots; abbreviations expanded (flag look-alikes); "Don't confuse" pairs in one line each. About a third of a page; don't repeat the tables.

## Coverage layer
- **Big picture** box after the primer: 2–3 sentences on what the lecture is really about, plus "Explain like I'm in 5th grade" lines for the 1–3 hardest mechanisms (same idea, no new facts, not childish).
- **Objectives map** at the end: objective (verbatim) → where the guide covers it → professor question numbers. Every objective maps to real content.
- **Reverse audit**: go back through the slides and ask "if the student read only this section, what testable point could still surprise them?" Add each real gap as a labeled "gap check" block. Check tables and lists member by member.
- **High-risk fact check** on every table and bullet: increased vs decreased, activation vs inhibition, deficiency vs excess, class/type numbers, CD4 vs CD8, receptor/cytokine/enzyme/drug names, numbers and units, "except/not".
- **Standalone wording**: each bullet makes sense on its own when searched (name the entity; no "this cell").
- **Cite pages in bullets** (`[L5 p.7]`); the citations also drive the picture matching.
- Sub-agent brief: `../study-system/prompts/guide-coverage-addons.md`. Transcript signals: `../study-system/prompts/said-in-lecture-from-transcripts.md`.
- When professors re-issue practice questions with new numbering, remap every question-number reference in the guide, drop removed ones, and rebuild.

## Comparison-table playbook (pick columns by discipline)
Keep column sets consistent across related tables; only include columns the sources support.
- **Anatomy:** structure; origin/foramen/course; branches; motor / sensory / parasympathetic; function; blood supply/drainage; lesion/clinical sign; mnemonic.
- **Genetics / foundations:** karyotype/genotype; gene/locus; mechanism and inheritance; parent of origin/anticipation; key labs; phenotype; classic presentation; diagnostic test; mnemonic.
- **Pathology:** pattern/entity; mechanism; classic cause; gross; micro; clinical consequence.
- **Organ-system blocks:** entity; mechanism; key findings (exam, labs, imaging, ECG); classic presentation; distinguishing feature vs look-alike; treatment.
- **Immunology:** cells/molecules (markers, cytokines, function); hypersensitivity I–IV (mediator, timing, example, test); immunodeficiencies (defect, cell, infections, labs, inheritance).
- **Micro:** organism; morphology/stain; virulence factors; transmission; disease; diagnosis; treatment.
- **Pharm:** drug/class; mechanism; indications; adverse effects; interactions/contraindications; resistance; antidote.

## Questions for the dashboard
- **Objective checks** (if the student reads guides): per lecture, 2–3 per verbatim objective + 1–2 per spoken exam signal, max 20 (`src:'oc'`; brief `../study-system/prompts/objective-check-questions.md`).
- **Professor questions first** (`../study-system/prompts/professor-questions-parser.md`): parse verbatim (stem, options, answer, rationale, figures). Turn pin/fill-in questions into multiple choice. Check every key and show problems as **answer-key fixes**; never silently change a professor's answer. Unkeyed questions: work out the answer from the slides and say "not keyed".
- **Then fill gaps** (`../study-system/prompts/nbme-style-questions.md`): ~4–8 NBME-style questions per lecture with thin coverage. Clinical vignette when possible, 2nd–4th order reasoning, 5 options, one best answer, at least one per objective, answer letters evenly spread, explanation for every option with slide cites, one-line hint.
- Keep IDs and option orders stable (a re-issued PDF changes `num`, never `id`). Hand off to `block-dashboard`.

## Pipeline
1. **Get the files** and render every page for picture matching.
2. **Extract.** 2-up handouts: crop each slide box with pymupdf (`get_drawings()`, rects ~300<w<400 and 200<h<300; `get_pixmap(clip=rect, dpi=150–200)`; `get_text(clip=rect)`). Full-page sources: one image per page. OCR image-labeled slides.
3. **Inventory:** source → slide/page → title → emphasis marker → objectives/study-guide bullets → topic → professor questions.
4. **Plan** in lecture order: each section's tables and where they go; collect active-learning questions and cases into "Practice cases"; list gap lectures for new questions. **Checkpoint:** show the outline and counts, wait for a yes. For many lectures, split writing across a few sub-agents (`../study-system/prompts/guide-section-writer.md`), one module per lecture, 2–3 running at a time.
5. **Build** HTML → PDF with Playwright/Chromium (`outline: true`, footer with page numbers + course/exam), portrait, in the profile's look:
   - Color-coded header per topic; zebra rows; ~8–9 pt tables; ⚡ for high-yield; tinted "know cold" rows.
   - Title page; clickable contents; bookmarks; lab guide atlas (anatomy); back-of-book index.
   - **Everything navigational is clickable**: contents entries are `<a href="#id">` with page numbers (render once, read link targets, rebuild); index page numbers in one color, then linked with pymupdf `insert_link` (LINK_GOTO) per number; save with `garbage=3, deflate=True`; verify every link.
   - **One guide per exam**: one cover and contents, a divider per part, shared source note and one index.
   - Final pages: where the sources disagree, all mnemonics, practice-case answers, practice-question map, source note (files used, unverified items, † general knowledge).
6. **Verify.** Contact sheets at low resolution; fix overflow, orphaned headers, clipped tables, broken images. Zoom in on picture rows and tables to confirm labels are readable and pictures match. Contents in lecture order with `S##: Title`. Spot-check 10+ facts and every new question's answer. Confirm every link lands on the right page.
7. **Deliver.** Send the PDF and save it. Reply briefly, output first: page count, bullets with pictures, number of tables and On the cadaver boxes, markers found, questions added, answer-key fixes, and anything not covered, unverified or from general knowledge.

## Working with the student
- Expect a few rounds of feedback; implement directional feedback cleanly.
- Clean, professional document style: dense but scannable, pictures beside words, tables where things get confused, everything in one file.
- Don't prescribe a study method; give options.
