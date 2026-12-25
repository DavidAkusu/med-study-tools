---
name: "report-a-problem"
description: "Use when the student says something in the study system is broken, wrong or annoying, or has an idea for it: saves a short request on her dashboard, where the person who maintains the tool can read it."
---

# Report a problem

First fix what you can fix yourself, such as a damaged record or a wrong answer in the bank. Send a request when the skills or the dashboard template need the change, or when she asks to.

She can also do this without you: **Report a problem**, under the dashboard's tabs. She never needs a GitHub account.

1. Write it from what she already told you. Ask at most one question, and only if the problem can't be understood without it.
2. **Leave out** her name, answers, scores, profile, lecture text, slides and Anki cards. Name the lecture or question ID instead.
3. Show her the text. When she agrees, save it to the dashboard's database as `reports/r` + the time in milliseconds:
   `{"kind":"Bug|Content|Idea","text":"what she did, what happened, what she expected","info":"plugin version, dashboard TEMPLATE_VERSION, skill or tab, question ID","version":"TEMPLATE_VERSION","ts":<milliseconds>,"status":"open"}`
4. Tell her it's saved and shows under **Report a problem**.

## Who can read requests
The maintainer sees them only if she has invited them to the dashboard. It's done once: open the dashboard, press **Share**, enter the maintainer's email, choose **Viewer** (not Editor), and send. A viewer sees only the requests on the page. Her answers, scores and plan are hidden from them by the database rules. The question bank is part of the page's file, so tell her a viewer could get at that. An Editor could read everything, so never suggest it. Never invite anyone for her.

If the dashboard is older than 1.2.0 (or has no `reports` rule), run `update-dashboard` first.
