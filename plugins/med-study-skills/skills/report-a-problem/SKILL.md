---
name: "report-a-problem"
description: "Use when the student says something in the study system is broken, wrong or annoying, or has an idea for it: writes a short report and gives a link that files it on the maintainer's board."
---

# Report a problem

First fix what you can fix yourself, such as a damaged record or a wrong answer in the bank. File a report when the skills or the dashboard template need the change, or when she asks to.

1. Get the report address: `REPORT_REPO` at the top of the main script in `../study-system/templates/block-dashboard-template.html`. If it's empty, give her the report text to send herself.
2. Write it from what she already told you. Ask at most one question, and only if the problem can't be understood without it.
   - **Title:** `Bug: …`, `Content: …` or `Idea: …`, under 80 characters.
   - **Body:** what she did, what happened, what she expected, the skill or tab, the question ID if there is one, the plugin version, and the dashboard's `TEMPLATE_VERSION`.
3. **Leave out** her answers, scores, profile, lecture text, slides and Anki cards. Name the lecture or question ID instead.
4. Show her the text and one link: `https://github.com/REPORT_REPO/issues/new?title=…&body=…`, both parts URL-encoded, under 7,000 characters. She presses the green button on GitHub to send it. Never file it for her, and never ask for or store a GitHub password or key.
5. If GitHub shows "404", she needs to sign in with the invited account, or accept the invitation in her email.
