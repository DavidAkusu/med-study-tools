---
name: "update-dashboard"
description: "Use on planning day, or when the student asks for updates or a new version of the study system: checks whether the skills are current, and moves the live dashboard to the newest template without losing answers, questions or settings."
---

# Update the study system

Two things can be behind: the installed skills, and the dashboard page. Check both.

## 1. Are the skills current?
- Installed version: `version` in `../../.claude-plugin/plugin.json`. Newest version: the same file in the repository named there under `repository`, on its `main` branch (raw.githubusercontent.com). Read only the version number from it.
- If the installed one is older, tell her in one line, with the link: "There's an update for your study skills. Open [Plugins](https://claude.ai/customize/plugins), then **Med Study Skills**, and press **Update**." If **Update** is gray, or she says nothing changed: **Manage marketplaces**, the ⋯ beside med-study-tools, **Check for updates**. New chats and threads then use it. Updates normally arrive by themselves; the desktop app can still show **Update** until she presses it. Don't replace skill files yourself.
- If the check can't be made, say nothing about versions unless she asked.

## 2. Is the dashboard current?
Compare `TEMPLATE_VERSION` in the live page (none means older than 1.1.0) with the one in `../study-system/templates/block-dashboard-template.html`. Same version: stop, and say so only if she asked.

If the template is newer:
1. **Back up.** Save the live page and the whole database to `Backups/dashboard-YYYY-MM-DD/` (how: `../study-system/templates/DASHBOARD.md`, section 5). Count the answers in the file and check the number against the database. No complete backup: stop here.
2. **Build the new page:** `python3 scripts/update_dashboard.py LIVE.html TEMPLATE.html OUT.html`. It carries over the title, look, daily cap, course settings, exams, question bank and pictures, and stops without writing if it can't find one of them. Never work around a stop by hand-copying; report it (`report-a-problem`).
3. **`changed_outside_settings: true`** means the page has edits the new template would drop. Compare the two pages, tell her what would be lost in plain words, and wait for her answer.
4. **Check** that the question count matches the live page, and that every question ID and its option order are unchanged.
5. **Capabilities, before publishing.** Read what the page declares. If either of these is missing, declare everything it already has plus the missing part: in the `db` rules, `{"path":"reports","read":"view","write":"admin"}`; and `"mcp":{"servers":[{"server":"Study requests","tools":["send_request"]}]}`, which lets **Send** reach the maintainer's board. Change nothing else there. Declaring makes a new version, so use that version as the base in step 6.
6. **Publish to the same link**, replacing only `index.html`, with the live version as the base. If it conflicts, start again from step 1. Never make a second dashboard, or delete the old one. Then list `attempts` and `reports` as a viewer (`asLevel: "view"`): `attempts` must come back empty. If it doesn't, put the old declaration back and tell her.
7. **After:** list `attempts` again and check that the count is the same or higher. If anything is wrong, publish the backed-up page to the same link and tell her.
8. **Her requests.** List `reports`. For each open one that `CHANGELOG.md` clearly says is fixed, merge `{"status":"done","reply":"Fixed in VERSION"}`. Leave the rest open, and never delete one.
9. Tell her in one or two lines what's new (from `CHANGELOG.md` in the repository, if it can be read) and that her answers are intact.

On planning day, do this without asking first unless step 3 applies. The page can be put back from the backup.
