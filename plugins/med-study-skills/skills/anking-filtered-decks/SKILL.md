---
name: "anking-filtered-decks"
description: "Use when the student uses AnKing (or another big premade deck) and wants the cards for their current lectures or watch list: filtered-deck searches, deck names, unsuspending, and ordering."
---

# AnKing Filtered Decks

Students on AnKing don't edit cards; they **pull the right cards into a filtered deck** for what they're studying now. Claude can't open Anki directly, so this skill writes searches the student pastes in, and walks them through the clicks.

## 0. Read the profile first
- Anki includes AnKing (or another premade deck with tags). If she has only school or her own decks, use `anki-slide-sync` instead. If she has both, this skill covers AnKing only; her school decks stay with `anki-slide-sync`.
- **What AnKing is for**, from the profile. If it's **board prep** (not her lectures), build searches from what she's finished: completed lectures (`lectures/*` status `completed`) and finished exams, plus her weak disciplines from `examResults/*` if they exist. Keep these decks small enough to fit beside her school decks (ask for a daily new-card number; default 20).
- Resources used (Sketchy, B&B, Pathoma…) decide which tag branches to search.
- The current exam's watch list (from `video-watch-list`) if there is one: it already maps lectures to videos, so build searches from it.

## 1. Get the real tag names
Never guess tag paths; they change between deck versions. Ask for a screenshot of the tag tree for each resource (Browse → sidebar → Tags, expanded one level below the resource), or for a tag copied from a card. Note the exact prefix (e.g. `#AK_Step1_v12::#B&B::…`).

## 2. Write the searches
- One search per exam or per week: `(tag:A OR tag:B OR …)`.
- Use `*` wildcards on the prefix so one search survives small version changes: `tag:*Sketchy*::01_Bacteria::01_*`.
- **Avoid characters Anki's search reads as syntax** inside tags, like `(`, `)`, `+`, `:` in names. Match on the folder number instead (`::01_*`) or wrap the whole term in quotes.
- Test logic: tell the student to paste the search into the **Browser** first and check the card count before making the deck.

## 3. Make the filtered deck
Walk them through Tools → Create Filtered Deck:
- Paste the search; set the limit high enough (e.g. 9999).
- **Order:** "Random" for mixed review close to the exam; "Order added" or "Ordered" to go video by video while learning. Give both options and let them choose.
- Uncheck "Reschedule cards based on my answers" only if they want a practice pass that doesn't change scheduling. Default is checked.
- Filtered decks **skip suspended cards** and **ignore the daily new-card limit**.
- **Name it so it nests** under their main deck: `::` makes a subdeck, e.g. `AnKing::[Course] Exam 2` or `[Course]::Exam 2 AnKing`. A filtered deck can live under a normal deck.

## 4. Unsuspending (the step that trips people up)
AnKing cards start suspended, so a filtered deck built on them comes up empty.
1. In the Browser, search `(their search) is:suspended`.
2. Select all (Cmd/Ctrl+A), then **Cards → Toggle Suspend** (Cmd/Ctrl+J).
3. Only toggle on a selection that is **all suspended**. On a mixed selection, Toggle Suspend suspends everything, which is the opposite of what they want. Always include `is:suspended` in the search before toggling.
4. Rebuild the filtered deck after unsuspending.

Say exactly which action you mean every time ("unsuspend", never just "toggle"), and confirm the card count before and after.

## 5. Deliver
Reply with: the searches in code blocks (one per deck), the deck names, the order choice, and the unsuspend steps. Offer to add "AnKing: [deck] · N cards" tasks to the dashboard week plan.
