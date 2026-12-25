---
name: "course-materials-pull"
description: "Use when the student wants their course materials pulled automatically: lecture PDFs, practice questions and recording transcripts from their LMS and lecture-capture site into their study folders, then guides, Anki and questions built."
---

# Course materials pull (LMS + recordings → the student's folders → guides, Anki, questions)

Each week Claude pulls the week's files from the school sites, files them, and starts building the week's materials, so the student doesn't download or upload anything.

## 0. Read the profile first
- **Learning platform** and **recordings platform** pick the section below (D2L Brightspace + Panopto is written out in full; others follow the same steps). Platform = none → skip this skill and ask for uploads.
- **Folder layout** from `course-map.md` (default: `<Block>/Lectures/Week N/`, `Lectures/Week N/Transcripts/` with raw `.srt` in `Transcripts/srt/`, `Practice Qs/`, `Anki/`, `Review Guides/`).
- **Study style:** reads guides → no "watch lecture" tasks. Watches lectures → keep recording links on the dashboard.

## Access (a signed-in browser)
- Use a browser Claude can drive that the student is signed in to: the Claude app's built-in browser or Claude in Chrome (read that browser's skill first). The school's single sign-on usually covers both the LMS and the recordings site.
- If a page lands on a login form, ask the student to sign in themselves, then retry. **Never type their password.**
- Fetch from inside a page on the same site (so the student's session applies): open any LMS page for LMS calls, any recording-viewer page for recording calls.
- Record the course IDs, site addresses and recording folder IDs in `course-map.md` the first time, so later pulls are fast.

## 1. Find the week's materials
### D2L Brightspace
- Course list: `/d2l/api/lp/<ver>/enrollments/myenrollments/?orgUnitTypeId=3` (filter `Access.IsActive`). API version: `fetch('/d2l/api/versions/')` → `le` LatestVersion.
- Table of contents: `/d2l/api/le/<ver>/<orgUnit>/content/toc` → modules and topics. Some courses put each week on one HTML page; fetch it and parse its `<a>` links (resolve relative links against the page URL): lecture PDFs, answer versions, activities, guides, practice questions, and recording links.
- Take the PDFs; skip PowerPoints unless a PDF is missing.
### Canvas
- `/api/v1/courses?enrollment_state=active`, then `/api/v1/courses/<id>/modules?include[]=items` and `/api/v1/courses/<id>/files`. Same rules.
### Blackboard / Moodle / other
- Read the course's content page in the browser and collect file links the same way. If the site blocks this, ask for a zip.

Recordings not posted yet have no link: list them and offer to re-pull later.

## 2. Transcripts
### Panopto
- Session list for a folder: POST `/Panopto/Services/Data.svc/GetSessions` with `{queryParameters:{folderID, maxResults:250, page:0, sortColumn:1, sortAscending:true, includeArchived:true, getFolderData:true, includePlaylists:true}}` → `d.Results[]` (`SessionName`, `DeliveryID`). Or take delivery IDs from the LMS links. If that call errors, read the session list from the folder page instead.
- Captions: GET `/Panopto/Pages/Transcription/GenerateSRT.ashx?id=<deliveryId>&language=0` → SRT (auto-generated; expect garbled terms).
- Session info: POST `/Panopto/Pages/Viewer/DeliveryInfo.aspx` with `deliveryId=<id>&responseType=json`.
### Zoom / Echo360 / Kaltura / other
- Use the viewer's caption or transcript download if there is one; otherwise skip transcripts and say so.

Watch for mislabeled recordings (a session's recording holding a different lecture). Check the content against the session's slides and report any mismatch.

## 3. Get the files into the student's folders
- **One download, not dozens.** Browsers may show a Save prompt for every download, so bundle the whole pull into ONE zip in the page and trigger a single download: fetch every file, write a store-only zip (folder paths inside = destination subfolders, UTF-8 names), click one temporary `<a download="<COURSE>_pull.zip">`, and tell the student once that a single Save prompt may be waiting.
- Captions on another site: fetch them on that site's page, keep them in `window.name` (survives navigation in the same tab), go back to the LMS, and add them to the same zip.
- Then, with the shell on the student's computer (if linked): wait for the zip in Downloads, extract it into the course folder, convert SRTs, and move the zip to a `_to_delete/` folder (don't delete without permission). If there's no shell, stage the files and write them into the folders, then say which Downloads file can be trashed.
- Names: keep the course's file names for PDFs; `<COURSE>_WNN_S##_<title>.srt` for captions (replace `/` and `:` with `-`). Leave Downloads as clean as before.
- Convert each SRT to readable text with a `[mm:ss]` marker per minute (drop indices and timestamps); save `.txt` in `Transcripts/` and `.srt` in `Transcripts/srt/`.
- No computer linked: send the zip to the student and say where each folder goes.

## 4. Build the week (hand-offs)
- **Review guide** (`exam-review-guide`): sections `S##: Title` in lecture order, plus the "Said out loud in lecture" box from transcripts (`../study-system/prompts/said-in-lecture-from-transcripts.md`): exam signals ("know this", "not tested"), slide corrections, poll answers, emphasized pearls, each with `S## mm:ss`. Where a spoken point contradicts the guide, fix the guide and note it.
- **Anki** (`anki-slide-sync`, or `anking-filtered-decks`): every "know this" gets an active card; "not tested" items get a low-yield tag.
- **Questions** (`exam-review-guide` → `block-dashboard`): parse the practice-question PDF; if a re-posted file differs from the saved one, diff the text, update the bank (keep IDs, renumber `num`) and save the new PDF under the old name.
- **Dashboard** (`block-dashboard`): the week's tasks per lecture, matched to the study style.

## 5. Report
Short, output first: what was pulled (counts per type), where it's saved, what isn't posted yet, any mislabeled recording, and the top spoken exam signals per lecture.

## On a schedule
A weekly pull (e.g. the evening before the planning day, plus a later run for recordings posted after class) can run as a scheduled task that uses the student's computer (the browser runs in the Claude desktop app, which must be open and online). Set one up only when asked.
