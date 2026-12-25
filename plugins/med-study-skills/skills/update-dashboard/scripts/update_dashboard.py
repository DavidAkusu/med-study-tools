#!/usr/bin/env python3
"""Move a live Block Dashboard page onto the current template.

    update_dashboard.py LIVE.html TEMPLATE.html OUT.html

Carries over the page title, THEME, CAP, CONFIG, EXAMS, the question bank and the
picture map. Everything else comes from the template. Answers and tasks are in the
dashboard's database, which this script never touches.

    update_dashboard.py --fingerprint PAGE.html

Prints the fingerprint of a page with its settings blanked (see known-templates.json).
"""
import hashlib
import json
import pathlib
import re
import sys

SETTINGS = ("THEME", "CAP", "CONFIG", "EXAMS")
BLOCKS = ("bankdata", "imgdata")
# Describes the page for search in Claude; published pages have it, the template doesn't.
SEARCH_TAG = r'<meta name="claude:search"[^>]*>\n?'


def const_span(page, name):
    """Return the (start, end) of the value in `const NAME = value;`."""
    starts = list(re.finditer(rf"^const {name} = ", page, re.M))
    if len(starts) != 1:
        raise ValueError(f"expected one `const {name} = ` line, found {len(starts)}")
    start = i = starts[0].end()
    depth = 0
    while i < len(page):
        c = page[i]
        if c in "'\"`":
            i += 1
            while i < len(page) and page[i] != c:
                i += 2 if page[i] == "\\" else 1
        elif page.startswith("//", i):
            i = page.index("\n", i)
        elif page.startswith("/*", i):
            i = page.index("*/", i) + 1
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif c == ";" and depth == 0:
            return start, i
        i += 1
    raise ValueError(f"`const {name}` has no end")


def block_span(page, block_id):
    """Return the (start, end) of the JSON inside a data script tag."""
    tag = f'<script type="application/json" id="{block_id}">'
    if page.count(tag) != 1:
        raise ValueError(f"expected one {block_id} block, found {page.count(tag)}")
    start = page.index(tag) + len(tag)
    return start, page.index("</script>", start)


def title_span(page):
    match = re.search(r"<title>(.*?)</title>", page, re.S)
    if not match:
        raise ValueError("the page has no title")
    return match.span(1)


def spans(page):
    found = {name: const_span(page, name) for name in SETTINGS}
    found.update({block: block_span(page, block) for block in BLOCKS})
    found["title"] = title_span(page)
    return found


def fill(page, values):
    for name, (start, end) in sorted(spans(page).items(), key=lambda s: -s[1][0]):
        page = page[:start] + values[name] + page[end:]
    return page


def fingerprint(page):
    # Text after CAP's semicolon is a free comment, so it is not part of the check.
    blank = fill(page, dict.fromkeys((*SETTINGS, *BLOCKS, "title"), ""))
    blank = re.sub(r"^const CAP = ;.*$", "const CAP = ;", blank, flags=re.M)
    blank = re.sub(SEARCH_TAG, "", blank)
    blank = re.sub(r"^const REPORT_REPO = '[^']*'", "const REPORT_REPO = ''", blank, flags=re.M)
    return hashlib.sha256(blank.strip().encode()).hexdigest()


def version(page):
    match = re.search(r"^const TEMPLATE_VERSION = '([^']+)'", page, re.M)
    return match.group(1) if match else "before 1.1.0"


def main(argv):
    if len(argv) == 2 and argv[0] == "--fingerprint":
        print(fingerprint(pathlib.Path(argv[1]).read_text(encoding="utf-8")))
        return
    if len(argv) != 3:
        sys.exit(__doc__)
    live, template = (pathlib.Path(p).read_text(encoding="utf-8") for p in argv[:2])
    values = {name: live[start:end] for name, (start, end) in spans(live).items()}
    questions = json.loads(values["bankdata"])
    pictures = json.loads(values["imgdata"])
    out = fill(template, values)
    after = {name: out[start:end] for name, (start, end) in spans(out).items()}
    if after != values:
        sys.exit("Stopped: a setting changed on the way. Nothing was written.")
    search = re.search(SEARCH_TAG, live)
    if search and not re.search(SEARCH_TAG, out):
        out = out.replace("</title>\n", "</title>\n" + search.group(0), 1)
    pathlib.Path(argv[2]).write_text(out, encoding="utf-8")

    known = json.loads((pathlib.Path(__file__).parent / "known-templates.json").read_text())
    match = known.get(fingerprint(live))
    print(json.dumps({
        "from": match or version(live),
        "to": version(template),
        "questions": len(questions),
        "pictures": len(pictures),
        "changed_outside_settings": match is None,
    }, indent=2))


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as error:
        sys.exit(f"Stopped: {error}. Nothing was written.")
