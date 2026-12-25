---
name: "video-watch-list"
description: "Use when the student wants a watch list for an exam: every lecture matched to third-party videos (Sketchy, Boards & Beyond, Pathoma, Bootcamp, etc.) with a watch / optional / in-house-only plan, as a PDF."
---

# Video Watch List

The student reads guides or watches lectures, then uses third-party videos to lock things in. Before an exam they want one page that answers: **for each lecture, which videos do I watch, which are optional, and where do I just rely on the in-house material?**

## 0. Read the profile first
- **Third-party resources** in `student-profile.md` decide the columns. Only include resources the student actually uses (e.g. Sketchy + Boards & Beyond; Pathoma; Bootcamp for anatomy). If none are listed, ask which ones before starting.
- **Course map** gives the lecture list (week, `S##: Title`) and the exam's coverage.
- **Study style:** "reads a guide instead of lecture" → videos are the main second pass, so mark more "watch". "Watches lecture" → keep videos to gaps and weak topics, so mark more "optional".

## 1. Get each resource's video list
Use the resource's own table of contents, never memory:
- A PDF or screenshot of the video index the student provides (Sketchy course outline, B&B section PDFs, Pathoma chapter list), or
- The student's Anki tags for that resource (AnKing tags mirror the video structure, e.g. `#B&B::…`, `#Sketchy::…`). Screenshots of the tag tree are enough.
Write the list as `resource → section → video number → title` so every row can cite an exact video ("Viruses 3.1–3.6", "Heme 3.4 Non-Hodgkin Lymphoma").

**Checkpoint:** "I have N lectures and video lists for [resources]. Missing: [e.g. B&B Pulm]. Build with what's here?"

## 2. Match lectures to videos
For each lecture, use its slides (and transcript if there is one):
1. Pull the lecture's key entities: organisms, drugs, diseases, cell types, named tests.
2. Count how often each entity appears in the lecture text (a rough weight: "diphtheria ~40 mentions").
3. Map entities to videos by title and section. A video counts if it covers a heavily weighted entity; a light mention becomes "optional".
4. Pick one **plan** per lecture:
   | Plan | Meaning |
   |---|---|
   | Resource A (e.g. Sketchy) | A covers it; the others are optional |
   | Resource B (e.g. B&B) | B covers it; A has nothing or little |
   | Both | Each covers part; say which part in the note |
   | In-house only | No video covers it well (cases, TBLs, school-specific topics): use the guide or lecture |
5. Every lecture gets a row, even "In-house only", so the student sees nothing was skipped.
6. Notes column: one short line for gaps and surprises ("No Sketchy for heme neoplasms", "O2 curve is in B&B Pulm, not Heme", "Capnocytophaga: in-house only").

Rules:
- Cite real section and video numbers only. If a topic might live in a section you don't have (another organ system's deck), say so in the note instead of guessing a number.
- Bold the must-watch videos; prefix optional ones with "opt:".
- Never copy video content, scripts or images. The list only names videos.

## 3. Build the PDF
- Landscape letter, one table: Week · Lecture (`S##: Title`) · one column per resource · Plan (colored chip) · Note.
- Header: "[Exam]: video watch list" plus a one-line subtitle, and a summary row of chips ("12 lectures · Sketchy", "9 · B&B", "6 · Both", "5 · In-house only").
- Week label only on the first row of each week; zebra rows; ~8.5 pt.
- Style from the profile's **Look** section (same palette and fonts as the dashboard and guides). If none is set, use the cozy default.
- HTML → PDF with Playwright/Chromium. Check it at low resolution for overflow and clipped cells before sending.

## 4. Deliver and hand off
- Save to the student's `Review Guides/` folder (or send the file), name it `[Exam] Video Watch List.pdf`.
- Reply short: counts per plan, notable gaps, anything you couldn't place.
- Offer the companion step: matching **Anki searches** for the same videos (`anking-filtered-decks` skill), and adding the videos as tasks on the dashboard (`block-dashboard`).

## Variants
- **Single-resource list** (e.g. Sketchy only): same table with one resource column; lectures with nothing go in a short "Not covered by [resource]" list at the end.
- **Bootcamp / anatomy:** use Watch / Skim / Skip (for now) / Just do the questions per Bootcamp section instead of resource columns.
