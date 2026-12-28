---
name: "report-a-problem"
description: "Use when the student says something in the study system is broken, wrong or annoying, or has an idea for it: saves a short request on her dashboard, and puts it on the maintainer's board when the Study requests connector is added."
---

# Report a problem

First fix what you can fix yourself, such as a damaged record or a wrong answer in the bank. Send a request when the skills or the dashboard template need the change, or when she asks to.

She can also do this without you: **Report a problem**, under the dashboard's tabs. She never needs a GitHub account.

1. Write it from what she already told you. Ask at most one question, and only if the problem can't be understood without it.
2. **Leave out** her name, answers, scores, profile, lecture text, slides and Anki cards. Name the lecture or question ID instead.
3. Show her the text. When she agrees, save it to the dashboard's database as `reports/r` + the time in milliseconds:
   `{"kind":"Bug|Content|Idea","text":"what she did, what happened, what she expected","info":"plugin version, dashboard TEMPLATE_VERSION, skill or tab, question ID","version":"TEMPLATE_VERSION","ts":<milliseconds>,"status":"open"}`
4. If you have the `send_request` tool from her **Study requests** connector, call it with the same `id` (the part after `reports/`), `kind`, `text` and `info`. When it answers OK, merge `{"board":true}` into the saved request. If it fails, leave the request as it is: she can press **Send it now** on the dashboard, and the board ignores a request it already has.
5. Tell her whether it's on the maintainer's board, or only saved under **Report a problem**.

## The Study requests connector
She adds it once: [Connectors](https://claude.ai/customize/connectors), **Add**, **Add custom connector**, the private address the maintainer gave her, the name exactly `Study requests` (capital S, small r), **No sign-in**. The first time she presses **Send**, Claude asks and she chooses **Allow**. The address is private: never ask her to paste it in a chat, and never write it in a file, on the dashboard or in a request. If she doesn't have it, she asks the maintainer.

## Who can read requests
With the connector, the maintainer reads them on the board and needs no invitation. Without it, the maintainer sees them only if she has invited them to the dashboard. It's done once: open the dashboard, press **Share**, enter the maintainer's email, choose **Viewer** (not Editor), and send. A viewer sees only the requests on the page. Her answers, scores and plan are hidden from them by the database rules. The question bank is part of the page's file, so tell her a viewer could get at that. An Editor could read everything, so never suggest it. Never invite anyone for her.

If the dashboard is older than 1.3.0 (or has no `reports` rule), run `update-dashboard` first.
