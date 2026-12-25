# Brief: "said out loud in lecture" points from transcripts

_Sub-agent brief for `exam-review-guide` / `course-materials-pull`. Fill in the `{…}` parts._

The student {reads the guide instead of watching lectures | watches lectures and wants the exam signals collected}. Transcripts (auto-captions, `[mm:ss]` markers) are in `{TRANSCRIPT DIR}` (some lectures are split into A/B/C parts; {NOTE ANY MISSING OR ODDLY NAMED RECORDINGS}). Guide sections are in `{WORKDIR}/content/<SID>.json`.

For each assigned lecture, read the WHOLE transcript and the existing guide section. Collect what the lecturer says out loud that a student would miss from the slides:
- explicit exam signals ("this will be on the exam", "know this", "I will ask", "you don't need to memorize", "not on the exam")
- corrections of slide errors, clarifications, numbers that differ from the slides
- verbal mnemonics, analogies, clinical pearls, "trick" distinctions that are emphasized or repeated
- answers given out loud to in-lecture polls or questions
Ignore filler, admin, and anything the guide already says clearly. Captions garble terms: interpret with the slides; never invent.

Write `said`: `[["<point, 1 line, plain student language, **bold** key term>", "<S## mm:ss>"], ...]`, usually 4–10 per lecture (fewer if the lecture adds little). Prefix "not on the exam" items with `**Not tested:**`. Add it to the section's JSON (keep everything else unchanged). No em dashes.
If a spoken point CONTRADICTS the guide, fix the guide text minimally and say so.
Test-build and look at one rendered page to check the box.

Final reply, short, per lecture: number of points, the most important exam signals, any contradiction fixed.
