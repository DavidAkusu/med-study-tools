#!/usr/bin/env python3
"""Checks to run before a release. Records the fingerprint of a new dashboard template."""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
PLUGIN = ROOT / "plugins/med-study-skills"
SKILLS = PLUGIN / "skills"
TEMPLATE = SKILLS / "study-system/templates/block-dashboard-template.html"
KNOWN = SKILLS / "update-dashboard/scripts/known-templates.json"
ALLOWED = {".md", ".json", ".py", ".html", ".txt"}

sys.path.insert(0, str(SKILLS / "update-dashboard/scripts"))
sys.dont_write_bytecode = True
import update_dashboard as ud  # noqa: E402

problems = []
version = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())["version"]
if f"## {version}\n" not in (ROOT / "CHANGELOG.md").read_text():
    problems.append(f"CHANGELOG.md has no entry for {version}")

page = TEMPLATE.read_text(encoding="utf-8")
known, mark, template = json.loads(KNOWN.read_text()), ud.fingerprint(page), ud.version(page)
if mark not in known:
    if template in known.values():
        problems.append(f"the template changed, but TEMPLATE_VERSION is still {template}")
    else:
        KNOWN.write_text(json.dumps({**known, mark: template}, indent=2))
        print(f"Recorded template {template} in known-templates.json; commit it too.")

files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT,
                       capture_output=True, text=True, check=True).stdout.splitlines()
problems += [f"{f} doesn't belong in this repository" for f in files
             if pathlib.Path(f).suffix not in ALLOWED and f != ".gitignore"]

print("\n".join(f"Problem: {p}" for p in problems) or f"Ready to release {version}.")
sys.exit(bool(problems))
