# Block Dashboard template: how Claude fills it

`block-dashboard-template.html` is the dashboard, emptied out: tabs (Week plan, Questions, Weak spots, Answer-key fixes, Look), layout buttons on each page, filters, the Ask Claude box, seasonal decorations (off until the student turns them on) and the cozy look. It ships with 3 demo questions and no tasks.

## 1. Fill in the settings (top of the main script)
| Setting | Fill from | Example |
|---|---|---|
| `CONFIG.blockName`, `blurb`, `eyebrow`, `tagline` (default handwritten note; the student's own note in the Look tab wins) | profile + course map | 'Cardio-Pulm', 'M2 · Fall Term' |
| `CONFIG.courses` | course map (must match `q.course`) | ['Cardio','Pulm'] |
| `CONFIG.boards` | profile's board exam date; leave empty if there is none. Pages from before 1.1.1 don't have it: add it after updating them | 'May 2030' |
| `CONFIG.defaultCourse` | first course | 'Cardio' |
| `CONFIG.weeks` | course map (order of the Week filter, must match `q.wk`) | ['Week 1',…,'Exam 1 mix'] |
| `EXAMS` | course map exams. **Months are 0-based in `new Date(y, m, d)`** | {date:new Date(2027,1,12), name:'Cardio Exam 1', when:'Fri Feb 12 · 9 AM'} |
| no exam dates yet | set `const EXAMS = [];` and take the demo exams out. The countdown then says "No exam date yet". Never put in a guessed date | |
| `CAP` | profile daily cap, in minutes | 360 |
| `DAYS` | leave as is: it computes the current Mon–Sun week | none |

Look: don't edit the CSS. Colors and fonts come from the `THEME` block (right after the `imgdata` script). Leave it empty for the cozy default, or fill it with the `style-dashboard` skill. The student can also restyle it themselves in the **Look** tab (color pickers, hex boxes, Google Fonts menus, presets, a readability check); a theme they save there is stored in the database (`settings/theme`) and wins over the `THEME` block.

## 2. Replace the question bank
If the demo questions stay for now, set their `course` to the student's courses. Otherwise, replace the JSON inside `<script type="application/json" id="bankdata">` (escape `</` as `<\/`). Images go in `<script ... id="imgdata">` as `{ "file.jpg": "data:image/jpeg;base64,…" }`, referenced in `q.img`.

```json
{"id":"CARDIO-W01-PQ-3","src":"prof|claude|oc","course":"Cardio","wk":"Week 1","topic":"Heart failure",
 "lec":"S04: Heart Failure · objective text","prof":"Lecturer","num":3,"week":"W01",
 "intro":"","stem":"…","opts":[["A","…"],["B","…"]],"ans":["B"],
 "why":{"A":"Wrong. …","B":"Correct. …"},"exp":"…","hint":"…","ref":"S04 slide 12",
 "img":[],"errata":"","note":""}
```

Rules:
- IDs use only letters, digits and `_ - . ~ : @ +` (no spaces or slashes), at most 200 characters, and each is used once. The page leaves out a question that breaks this, has no `stem`, or has an `ans` letter missing from `opts`, and names it in a line under the tabs.
- IDs never change once published, because answer history is keyed by them.
- Never reorder an existing question's options.
- `errata` = an answer-key fix; it shows up on the Answer-key fixes tab.
- The Questions tab has a **Lecture** filter that builds itself from `lec`, grouped by course + the ID before the ":". Start `lec` with the same lecture ID every time ("S04: Heart Failure"). Add every new course to `CONFIG.courses`.

### Pictures: keep them out of the page
A page can be about 16 MB at most, and pictures inside it (base64) use that up after roughly 80 to 100 slide-sized figures. So put pictures beside the page:
- Save each one as a JPEG, at most about 1200 px wide and 150 KB, in an `img/` folder.
- In `imgdata`, map the name to the path: `{ "s04-ecg.jpg": "img/s04-ecg.jpg" }`. `q.img` stays the same. Existing base64 pictures keep working.
- Publish the page and its pictures together from files (`index.html` plus `img/...`, up to 256 files a call). A republish that names only `index.html` keeps the pictures already there.

## 3. Publish
Publish the page as an artifact, then declare its capabilities (with the Artifact tool, publish first, then declare): `{"db":{"rules":[{"path":"","read":"admin","write":"admin"},{"path":"reports","read":"view","write":"admin"}]}, "sample":{}, "user":{}, "mcp":{"servers":[{"server":"Study requests","tools":["send_request"]}]}}`. The `mcp` entry lets **Send** use the student's own "Study requests" connector (exact name) to put a request on the maintainer's board; declare it even if the connector isn't added yet, because requests are then saved and can be sent later. The `reports` rule lets a viewer she invites read the requests she sends with **Report a problem**, and nothing else in the database. The `admin` rule keeps the student's tasks and answers private to them (and any Editor they invite); without it, anyone signed in who has the link can read them.
- `db` stores the week tasks, answer history (with confidence), and the questions and lecture progress that `lecture-tutor` saves (`questions`, `lectures`); the page shows `questions` live
- `sample` powers the Ask Claude box
- the Look tab saves the theme to `settings/theme`, and the layout buttons save to `settings/views`, in the same database
- `user` identifies the viewer

Save the link in `student-profile.md`. After that, always update the same link; never publish a second dashboard per term.

## 4. Week plan = database, not HTML
Tasks live in the artifact database's `tasks` collection. Claude writes them with the artifact data tool, so no republish is needed. One document per task:

```json
{"day":"2027-02-08|later","order":1,"title":"Read guide S04 → objective check","kind":"anki|review|qs|cal|life|setup",
 "mins":50,"time":"8 AM","note":"","url":"","done":false}
```

`cal` tasks (calendar events) don't count toward the daily cap. Answer history (`attempts`) fills itself as the student answers questions.

## 5. Saving, and getting answers back
- Answers live in the database, not in the page. Republishing the page never touches them. Deleting the dashboard deletes them, so never delete it to fix a problem.
- A change that can't be saved is kept on that device (browser storage, keys `bd.pend.*`) and sent by itself when the connection returns or the page is next opened there. The line under the tabs says how many are waiting.
- **Backup, weekly on planning day and before any change to the page:** list `attempts`, `tasks`, `questions`, `lectures`, `cards`, `cardRequests`, `examResults`, `drills`, `ankiBlocks`, `ankiIndex`, `reports` and `settings` with the artifact data tool, following the cursor until it is empty, and save them as one JSON file, `{ "attempts/ID": {...}, ... }`, in `Backups/dashboard-YYYY-MM-DD.json`. Keep the last four. Check that the number of answers in the file matches the dashboard.
- **Restore:** only when she asks. Read what is there now, show what would change, then write back only the missing or damaged documents, at most 50 per call. Never write an older answer over a newer one (compare `ts`).

## 6. Moving a live page to a newer template
Use the `update-dashboard` skill. `TEMPLATE_VERSION` at the top of the main script belongs to the maintainer: never change it on a live page.
