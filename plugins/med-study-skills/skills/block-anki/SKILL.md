---
name: "block-anki"
description: "Use when the student starts an exam block and sends its in-house Anki deck, finishes a lecture and wants its cards switched on, misses a question and wants a card for it, says \"export my new cards\", is in exam week and wants her weak-spot cards, or has finished an exam and wants to set that block's cards aside."
---

# Block Anki (selective cards for two-week exam blocks)

Anki is where she reviews. Claude decides **which** cards she reviews: the high-yield core of her in-house deck, plus cards made from her real mistakes, organized around her exam block and set aside after the exam. The goal is a daily Anki load she can keep up with after a full study day.

Files: `make_apkg.py` (in this skill's folder) builds card files with embedded slide images, standard library only. For reading and editing her in-house `.apkg`, follow the unpack and slide-crop steps of `anki-slide-sync` (Pipeline 1–2).

## 0. Read first
- `student-profile.md`: Anki setup (which decks are school decks, AnKing for boards and from when), `ankiMinutes` (daily Anki time on class days, as a maximum; default 25), cards per lecture (core default 15–20).
- `course-map.md`: the active exam, its date, its lectures (IDs like S14) and their PDFs.
- Dashboard database: `ankiBlocks/{BLOCK}`, `ankiIndex/{BLOCK}-{LEC}`, `cards/*`, `cardRequests/*`, `attempts/*`, `questions/*`, `lectures/*`.
- `BLOCK` = course + exam, e.g. `PHYS-E5`. Take the course and exam from **this year's** `course-map.md`, not from the deck's name: inherited decks often use an older course layout ("Exam 5" when the course now has 4 exams). Tags used everywhere: `blk::PHYS-E5`, `lec::S14`, and one of `ba::core`, `ba::extra`, `ba::gap`, plus `ba::keep` on cards worth keeping after the exam.

## 1. Start of block (she sends the block's in-house deck)
**Checkpoint first:** "Your deck has N cards across these lectures: … I'll mark about 15–20 per lecture as core, about 5 of those as keep, and pause the rest. Go?"

For each lecture's cards:
1. **Pick core** (15–20 **notes** per lecture, fewer for short lectures, never padded; also keep it under about 35 **cards**, since one cloze note with c1–c8 is 8 cards to review): cards for the official objectives, mechanisms the rest of the lecture builds on, professor-emphasized slides, and concepts from professor practice questions. Skip trivia, duplicates and cards on "not testable" slides.
2. **Pick keep** (about 5 of the core): foundational for later blocks and boards (core physiology, mechanisms, drug classes). Not exam-specific details.
3. **Everything else** gets `ba::extra`. It's paused, not deleted.
4. **On core cards only**, add a short **WHY** (mechanism, 1–3 lines) and the **SLIDE**, in one box at the **top** of the card's existing back/extra field. Never add fields or change her note types, or the import breaks. Keep the card's own wording, images and professor quotes.
   - **The card already has a slide image** (common in inherited decks): don't add another. Put the matching slide number from this year's PDF in the box ("Slide 19, 2026").
   - **No image:** add the slide image that supports the card, matched by content, with lecture and slide number.
   - Style the box with inline styles that stay readable on a dark background too (a light box with dark text is fine).
5. Tag every note: `blk::…`, `lec::…`, and `ba::core` / `ba::extra` (+ `ba::keep`). Set each note's modified time to now, so the import updates it in place (same note IDs and GUIDs, same review history).
6. Save `ankiIndex/{BLOCK}-{LEC}` for each lecture: `{"block":"PHYS-E5","lec":"S14","notes":[{"nid":1712345678901,"front":"first 150 chars, no HTML","tag":"core|extra","keep":true}]}`. This is how later cards avoid duplicating hers.
7. Save `ankiBlocks/{BLOCK}`: `{"block":"PHYS-E5","exam":"PHYS Exam 5","examDate":"2027-01-22","deck":"<her deck name>","gapDeck":"PHYS::Exam 5::My cards","ankiMinutes":25,"lectures":{"S14":{"title":"…","core":18,"keep":5,"extra":40,"released":false}},"startedAt":"YYYY-MM-DD","archivedAt":null}`.
8. Send the updated `.apkg` and these steps, in order:
   - **Import it** (File → Import). It updates her existing cards.
   - **Pause the whole block for now** (Browse, paste, select all, Cards → Toggle Suspend): `tag:blk::PHYS-E5 -is:suspended`
   - **Deck options** for this deck: new cards/day = 25, maximum reviews/day = `ankiMinutes × 5` (about 12 seconds a card).
   - Lectures she has already finished: switch them on now (section 2).

   - Inherited decks often carry bright text highlights that are hard to read in night mode. Don't restyle her cards here; mention it in one line and offer `anki-slide-sync` to fix them.

## 2. A lecture is finished (switch its core cards on)
When `lectures/{id}` is `completed` (or she says she's done with it), give her the search and mark `released:true`:
`tag:blk::PHYS-E5 tag:lec::S14 tag:ba::core is:suspended` → select all → Cards → Toggle Suspend.
Always include `is:suspended`: Toggle Suspend on a mixed selection would pause the active ones. The dashboard's Anki tab shows the same search with a copy button.

## 3. A card for a mistake
A card is earned by a **real knowledge gap**, not a slip:
| Attempt | Card? |
|---|---|
| Wrong + `knew` (confident miss) | Yes |
| Wrong + `guess`, `unsure` or `forgot` | Yes: she didn't know it |
| Wrong + `5050` | Only if the same `concept` was missed before; otherwise offer one in chat |
| Same `concept` missed twice, any confidence | Yes (one card set for the concept, not one per miss) |
| She asked (`cardRequests/{questionId}`, from the dashboard's "Make an Anki card" button or chat) | Yes |
| Correct, any confidence | No |

**Before writing, check for duplicates** in `ankiIndex/{BLOCK}-*` and in `cards/*`:
- **Her deck already covers it** → don't write a card. Save `cards/<BLOCK>-COV-<nid>` = `{"block":"…","lec":"…","status":"covered","nid":1712345678901,"fromQ":["…"]}`, so the Anki tab shows `nid:123,456 is:suspended` to switch those cards on. After she's been given that search in an export reply, set `status:'switched'`.
- **No `ankiIndex` for that lecture** (block not started, or that lecture's deck not sent): write the card anyway and say in one line that you couldn't check her deck for it.
- **A Claude card already covers it** → update that card (same `id`) instead of making a second one.
- Otherwise write **1–2 cards**, in the style of her deck:
  - One retrieval target per card. Cloze for facts (with a question-style hint: `{{c1::inactivated::which state?}}`), basic for "why/what happens" questions.
  - `why`: 1–3 lines of mechanism.
  - `slide`: the slide that supports it (crop it from the lecture PDF; match by content). No supporting slide → no image, and `supplemental` says what is from outside her slides and where from.
  - `pq`/`pa` (optional): a 1–2 sentence application question and its answer, only when it adds something. Most gap cards should have one; skip it on simple facts.
  - Tags: `blk::…`, `lec::…`, `ba::gap`, plus `ba::keep` if foundational.

Save each to `cards/{id}`, id `<BLOCK>-GAP-<nnnn>`:
```json
{"id":"PHYS-E5-GAP-0001","block":"PHYS-E5","lec":"S14","status":"pending","type":"cloze",
 "text":"… {{c1::inactivated::which state?}} …","front":"","back":"",
 "why":"…","slideRef":{"file":"S14_Excitable_Cells.pdf","n":30},"source":"S14 Excitable Cells · Lecturer · slide 30",
 "pq":"…","pa":"…","supplemental":"","tags":["blk::PHYS-E5","lec::S14","ba::gap","ba::keep"],
 "fromQ":["PHYS-E5-LT-S14-11"],"concept":"inactivated vs deactivated Na+ channel","createdAt":"YYYY-MM-DD"}
```
Mid-session in chat: show the card (front, then "Show answer"), save it as `pending`, and say "Added to tonight's cards." Don't make her export each one.

## 4. "Export my new cards"
1. Gather `cardRequests/*`, and real gaps in `attempts/*` with `ts` after `ankiBlocks/{BLOCK}.lastExportAt` (ms; none yet = since `startedAt`) (section 3); write their cards.
2. Take every `cards/*` with `status:'pending'`. Crop each `slideRef` slide to an image (about 1100 px wide, JPEG; shrink bigger renders).
3. Write `cards.json` (`deck` = the block's `gapDeck`; each card's `id`, `type`, `front`/`back` or `text`, `why`, `slide` path, `source`, `pq`, `pa`, `supplemental`, `tags`) and run: `python3 make_apkg.py cards.json "<BLOCK> new cards <YYYY-MM-DD>.apkg"`.
4. Give her the file, then mark those cards `status:'exported'`, `exportedAt`, set `ankiBlocks/{BLOCK}.lastExportAt` to now (ms), and delete handled `cardRequests`.
5. Reply: "N new cards (M with practice questions). Import: File → Import, or open the file on your phone. Also switch on these cards your deck already had: `nid:… is:suspended`" (only if any are `covered`).
Re-exporting a card (same id) updates it in Anki; it never makes a copy.

## 5. Exam week (the 7 days before the exam)
Give her a **weak spots** filtered deck (Tools → Create Filtered Deck), limit 9999, order "Random":
`tag:blk::PHYS-E5 -is:suspended (tag:ba::gap OR prop:lapses>=2 OR rated:7:1)`
That is: her mistake cards, cards she keeps forgetting, and cards she pressed Again on this week. If her daily time is tight, she does this deck instead of her normal reviews.

## 6. After the exam (set the block aside)
1. **Pause everything except keep**: `tag:blk::PHYS-E5 -tag:ba::keep -is:suspended` → select all → Toggle Suspend.
2. **Keep cards go to Foundations** (one-time setup: a deck called `Foundations` with its own options: new cards/day 0, maximum reviews/day 20): `tag:blk::PHYS-E5 tag:ba::keep` → select all → Change Deck → `Foundations`.
3. Set `ankiBlocks/{BLOCK}.archivedAt`. Nothing is deleted; she can switch any lecture back on with section 2's search.
In August 2027, when AnKing starts, Foundations stays as her own base beside it.

## 7. Keep it small
- Daily time = `ankiMinutes` on class days. If her reviews would go over (core released this week × about 4 reviews each + gap cards), release fewer core cards (the most fundamental first) and say so in one line.
- At most 5 gap cards per lecture unless she asks for more. Prefer switching on her deck's card over writing a new one.
- Never add every card of a lecture. "Extra" exists so she can choose more, not so Claude adds more.

## Quick reference
| Moment | Claude does | She does |
|---|---|---|
| Block starts | Picks core/keep, adds WHY + SLIDE to core, tags, saves index | Imports once, pastes "pause the block" search |
| Lecture finished | Gives the switch-on search | Pastes it, Toggle Suspend |
| Real mistake | Checks for duplicates, writes 1–2 cards (or switches one on) | Nothing |
| Evening | "export my new cards" → one `.apkg` | Imports it |
| Exam week | Weak-spots filtered deck search | Studies that deck |
| After exam | Pause-all-but-keep search, keep → Foundations | Pastes two searches |

## Common mistakes
- Adding fields or changing note types on her in-house deck. The import then asks to change note types and can create duplicates.
- Toggle Suspend without `is:suspended` in the search, which pauses active cards instead.
- Writing a new card when her deck already has one. Switch hers on instead.
- A card for every wrong answer. Only real gaps earn a card.
- Attaching a slide that doesn't contain the fact. No slide is better than the wrong slide.
- Building the file without `make_apkg.py`, or changing a card's `id`: the card would import as a copy.
