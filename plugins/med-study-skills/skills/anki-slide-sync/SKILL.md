---
name: "anki-slide-sync"
description: "Use when the student gives lecture PDFs plus Anki decks (.apkg) to attach each slide to its matching card, audit old or inherited decks against this year's slides, fix errors, and add missing cards."
---

# Anki Slide Sync

The student sends one or more lecture PDFs plus the matching Anki deck(s): school decks, decks inherited from upperclassmen, or their own. Return one updated `.apkg` per lecture that imports with File → Import and updates the existing cards in place.

## 0. Read the profile first
- **Anki type:** school/upperclassman or own decks → this skill. Only AnKing → use `anking-filtered-decks` instead. Both (e.g. school decks for lectures, AnKing for boards) → this skill for the school/own decks, `anking-filtered-decks` for AnKing. None → skip.
- **Cards per lecture** cap (default ~65 active, hard max ~75), **study style** (watches lectures → export unwatched lectures suspended), **night mode** (yes/no), **Look** (card colors), and the deck hierarchy, e.g. `M1 › Fall › [Course] › Week N › S##: Title`.
- Record the course's inherited decks and which one is the base per exam in `course-map.md` (under Anki), so later syncs don't re-decide.

## What the student gets
1. **Every slide attached to the card(s) it supports**, on the back with a "Slide N" label.
2. **A list of slides with no card** (fine if none are high-value or highlighted).
3. **For older decks** (from a previous year): audit every card against THIS year's slides; fix spelling, wording and outdated facts; add cards for new content, prioritizing high-value or highlighted slides.
4. Decks paired to PDFs by session number and title, by content (this year's sessions often sit in a different week of old decks).
5. **About 65 active cards per lecture** (short lectures fewer, never padded). Extras get `low_yield` and are exported suspended, with the same quality pass.
6. Cards styled to match the dashboard (see "Card style").
7. **Session naming `S##: Title`** for deck names and session chips. File names stay colon-free: `[COURSE] W<N> - S## <title>.apkg`.

Emphasis markers come from `course-map.md` (high-value badges, yellow highlights, "understand concept" tags, active-learning question → answer slide → rationale slides). Keep each card's type: cloze for facts, image occlusion when the card asks to recognize a labeled diagram.

## Card-writing standard
Apply to every new card, and to every existing card in an upgrade pass:
1. **Hint on every cloze:** `{{cN::answer::question-style cue?}}`, e.g. `{{c1::IL-4::Which cytokine?}}`. The cue names the dimension of recall and never leaks the answer (no synonyms, initials, letter counts or menus). Hidden answers 1–2 words, 3 max; 4+ = rewrite (move the rest to visible text, same cN).
2. **Standalone fronts:** each card makes sense shuffled among thousands from other courses. No "this disease / the above / on this slide / per Dr. X" unless the referent is on the same front. Image-occlusion headers name the diagram and what is masked.
3. **Back = Why + ELI5 + slide**, above existing content: `<div class="why"><b>Why:</b> mechanism / clinical meaning / key contrast</div><div class="eli5"><b>Explain like I'm in 5th grade:</b> same idea, plain words, no new facts</div>`, then the "Slide N" block(s). If only a practice-question explanation supports a fact, say so in Why.
4. **Objective + gap check:** every objective, professor practice-question concept, and highlighted/boxed slide maps to an ACTIVE card that makes the student produce the answer. Then reverse-audit: "if the student learned only this deck, what testable point could still surprise them?" Add a note per real gap (`new` + `gapfill`); if that passes the cap, move the weakest cards to `low_yield` rather than skip a real gap. Transcript "know this" signals get active cards; "not tested" items go to `low_yield`.
5. **High-risk fact check:** increased vs decreased, activation vs inhibition, deficiency vs excess, class/type numbers, CD4 vs CD8, receptor/cytokine/enzyme names, numbers and units, "except/not", slide errata.
6. **Unreadable or conflicting ≠ low yield:** flag "confirm in lecture", keep it active, note both values when slides disagree.
7. One retrieval target per note; c1+c2 only for independent facts; tables test discriminating features; lists only when the lecture expects the whole list.
Keep the base deck's note types and the student's deck hierarchy.

## Card style (matches the dashboard)
- Colors from the profile's **Look** (the same theme as the dashboard); fonts limited to ones Anki can show (system fonts, or a free font file shipped in the deck's media).
- **Back field as rounded boxes with a pill label** (inline styles, so they work on mobile and any note type): **ANSWER** first on Basic cards, **WHY**, **EXPLAIN LIKE I'M 5**, **NOTES** (any other old content), **SLIDES** (each slide in its own framed card labeled "Slide N"), then a small session chip from the session tag. Fixed ~15 px text, dark ink on a light box so it reads in night mode.
- Tables in fields: tinted header cells, rounded borders.
- **No bright-yellow highlights, ever.** Old decks often use yellow text or yellow backgrounds that become unreadable in night mode. Replace them in every field with a soft tint (e.g. `background:rgba(191,131,96,.28);color:inherit;border-radius:3px;padding:0 2px`). Any highlight must read in light and night mode.
- **Note-type CSS** (a named, versioned block like `/* study-style v1 */`) appended to each note type the deck uses: content on a soft rounded panel, bold accent cloze, dashed answer divider, a night-mode version. Replace an older version of the block if present. If the student uses a background-image add-on, make `.card` transparent so it shows through.
- **Never restyle note types shared with another deck** (e.g. AnKing's note type), because the CSS would change every card in that deck too.
- Note-type CSS reaches the student's collection on import when the incoming note type is newer. For a style-only change, ship a tiny package with one note per note type.
- Render the front and back of a cloze, a Basic and an image-occlusion card with Playwright in light AND night mode, look at them, and send the student a preview image.

## Pipeline
### 1. Unpack and inspect decks
- An `.apkg` is a zip. `meta` = `b'\x08\x03'` means the modern format: `collection.anki21b` is zstd-compressed SQLite, `media` is a zstd protobuf (`anki.import_export_pb2.MediaEntries`), numbered files are zstd-compressed media; `collection.anki2` is just a "please update" stub. Older packages have a plain-SQLite `collection.anki2` / `collection.anki21` and a JSON `media` map.
- `pip install --break-system-packages zstandard pymupdf anki`. Register a `unicase` collation before querying or vacuuming the SQLite.
- Dump notes (id, mid, tags, fields split on `\x1f`) and note types/fields/templates. Check which field renders on the back.
- Decks with a **Source** field (e.g. `S57-9 ⚡`) map directly from it; others map by reading content against slide text.

### 1b. Huge inherited decks (300–500 MB)
- Don't copy the whole package. Map the target notes and the media they reference, then on the student's computer unzip only those media entries, tar them, split into ~9 MB parts, and copy the parts. Rebuild a reduced `.apkg` locally (copy the SQLite, delete other notes/cards/revlog, vacuum, zstd-compress, write a MediaEntries with only the kept entries renumbered). Verify by importing into a scratch collection (missing media = 0).
- Compare decks by note GUID overlap before choosing a base; re-shares of one deck carry the older cards plus edits.
- For many lectures, run one sub-agent per 2–5 lectures, each in its own work folder with one shared brief; 2–3 at a time.

### 2. Crop slides from the PDF
2-up handouts: find each slide box with pymupdf `page.get_drawings()` (rects ~300<w<400, 200<h<300, dedupe by y0), then `page.get_pixmap(clip=rect, dpi=200)` and `page.get_text(clip=rect)`. 1-up PDFs: one image per page. Yellow highlight score = pixels with R>220, G>220, B<90 (subtract any badge's fixed count). Number slides in PDF order. Build 2×3 montages to eyeball image-only slides.

### 3. Build with the official `anki` Python library
```python
from anki.collection import Collection, ImportAnkiPackageRequest, ImportAnkiPackageOptions, ExportAnkiPackageOptions, DeckIdLimit
col = Collection('work/c.anki2')
col.import_anki_package(ImportAnkiPackageRequest(package_path=src, options=ImportAnkiPackageOptions(with_scheduling=True)))
name = col.media.write_data('S12_slide_06.jpg', jpeg_bytes)   # use the returned (normalized) name
# edit: note = col.get_note(nid); note.fields[i] = ...; note.add_tag('edited'); col.update_note(note)
# new:  note = col.new_note(col.models.get(mid)); ...; col.add_note(note, did)
col.export_anki_package(out_path=out, options=ExportAnkiPackageOptions(with_scheduling=True, with_deck_configs=False, with_media=True, legacy=False), limit=DeckIdLimit(did))
```
- Export to a local work folder, then copy it to the output folder.
- Slides as JPEG quality ~85.
- Edit with exact replacements (assert the old text exists) or a full-field set. Never retype a field from memory.
- Never add new cloze numbers to existing notes (the cards may not appear on import); put the fact in Extra or make a new note.
- Image-question cards: slide on the FRONT. Active-learning cards: front = shortened vignette + options; back = answer + question slide + rationale slides.
- Inherited decks: move the lecture's cards into the deck named for THIS year's session (`S##: Title`) and export that deck. New cards use the base deck's note type.
- **Upgrade passes on decks the student is already studying:** edit in place (same note IDs and cloze numbers) so progress survives; tag `upgraded`.

### 4. Tags (add the year, e.g. `new_2027`, if the student keeps decks across years)
- `edited`, `new`, `gapfill`, `upgraded`, `styled`
- `low_yield` (beyond the cap, exported suspended)
- `not_this_year_<S##>` (old card with no matching slide this year: fixed, exported suspended)
- `AL_question`, `quiz_image`
- A session tag on every note (`[COURSE]_W<N>_S##`), because re-imported cards stay in their old decks.

### 5. Verify before sending
Fresh collection → import the base (or the version the student has) → import the new one. Expect `updated = old note count`, `new = added notes`, `duplicate = 0`, `conflicting = 0`, no missing media, suspended count as intended, style CSS present. Check in code: every cloze has a non-empty cue that doesn't contain the answer, no hidden answer over 3 words, every note has Why + ELI5, no field contains bright yellow (`ffff00`, `rgb(255,255,0)`, `yellow`), every session deck is named `S##: Title`. Render a cloze and an image-occlusion card and look.
- Big files (~30 MB+) may not send or save: re-encode media (max ~1200 px, JPEG q70), re-export, re-verify.

### 6. Deliver
Save to the course's `Anki/` folder (a new dated subfolder) and send the files (for many decks, a preview image + the folder location). Include:
- Per deck: active cards, fixed facts, new/gap cards
- Search tags
- Facts that were wrong in the old deck and are now fixed
- Anything inferred or conflicting ("confirm in lecture"); any missing part of a lecture
- Import notes: existing cards keep their deck and suspend state; to suspend newly tagged low-yield cards: Browse → `tag:low_yield -is:suspended` → select all → Cmd/Ctrl+J; to gather a session: Browse → `tag:[COURSE]_W<N>_S##` → select all → Change Deck (Cmd/Ctrl+D).

## Audit checklist for old decks
- Typos (meosis, infaction, eosinophlic, complimentary, subscapular→subcapsular…)
- Facts that changed or conflict with this year's slides (e.g. cffDNA is placental DNA fragments; C1s cleaves C2; MASP-2, not MBL, cleaves C4; RNA viruses use RNA-dependent RNA polymerase, not reverse transcriptase; megakaryocytes have one multilobed nucleus)
- Mechanistically wrong wording (isochromosome = transverse centromere division; homologous recombination = prophase I)
- Bright-yellow text or highlights → soft tint
- High-value or highlighted slides with no card → add cards
- Numbers that differ from this year's slides → update
- Slides marked "do not memorize" / "not for exam" → no new cards
