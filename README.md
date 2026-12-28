# Med study tools

Study skills for medical students using Claude, with a dashboard for the week plan, practice questions, weak spots and Anki. The plugin holds 15 skills, a dashboard template and the prompts the skills use. It contains no student data and no course material.

## Install
Adding the marketplace and installing the plugin are two separate steps. Without the second one, no skills are added.

1. **Add the marketplace.** In Claude, open [Customize > Plugins](https://claude.ai/customize/plugins), choose **Add > Add marketplace**, and enter `DavidAkusu/med-study-tools`.
   Worked: **Med Study Skills** can now be chosen on the Plugins page.
2. **Install the plugin.** Open **Med Study Skills** and add it. Do this on the Plugins page of the chat view (or claude.ai), which adds it to the account. The Code view of the desktop app offers **Add to this computer** instead, which is not the one to use here.
   Worked: it's listed with your own plugins, switched on, and its **Skills** tab shows 15 skills.
3. **Turn on updates.** On the Plugins page, open **Manage marketplaces**, then the **⋯** menu beside **med-study-tools**, and turn on **Sync automatically**. To get an update right away, press **Check for updates** in the same menu. (The plugin's own ⋯ menu doesn't have it.)
   Worked: the commit beside **Synced commit** changes. A notice that executable files may differ is normal after an update that changes a script.
4. **Create a project** and paste `project-instructions.txt` into its instructions. This is needed once; the full rules are in the plugin.
5. Say "set up my study system".
   Worked: Claude starts the setup questions. If it says the study skills aren't installed, go back to step 2.

In Claude Code: `/plugin install med-study-skills --marketplace DavidAkusu/med-study-tools`

## Requests from students
**Report a problem** on the dashboard saves a request in that dashboard's own database, and it reaches the maintainer in one of two ways.

- **Straight to a private board.** The student adds a custom connector named exactly `Study requests`, with one tool, `send_request`, at a private address the maintainer runs and gives them. The dashboard calls it when they press **Send**. The address and any keys never belong in this repository or on the dashboard. Without the connector, the request stays saved and can be sent later.
- **By invitation.** The maintainer needs one invitation from the student: **Share** on the dashboard, the maintainer's email, **Viewer**. Opening the dashboard's link then shows a list of requests and nothing else from the database.

## Release a change
1. Edit the files. For a change to the dashboard template, also raise `TEMPLATE_VERSION` in it.
2. Raise `version` in `plugins/med-study-skills/.claude-plugin/plugin.json`. Without this, nobody receives the change.
3. Add a line to `CHANGELOG.md`.
4. Run `python3 check.py`, then open a pull request and merge it into `main`. Don't push to `main` directly: users report that only a merged pull request sets off **Sync automatically** ([issue 93825](https://github.com/anthropics/claude-code/issues/93825)).

Never commit student profiles, answers, slides, transcripts or Anki decks here.
