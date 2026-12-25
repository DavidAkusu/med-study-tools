#!/usr/bin/env python3
"""Build an Anki .apkg of study cards with embedded slide images. Standard library only.

Usage:  python3 make_apkg.py cards.json out.apkg

cards.json:
{
  "deck": "PHYS::Exam 5::My cards",
  "cards": [
    {"id": "PHYS-E5-GAP-0001",            # stable: same id = same note, re-import updates it
     "type": "basic",                      # or "cloze"
     "front": "…", "back": "…",            # basic
     "text": "… {{c1::answer::hint?}} …",  # cloze
     "why": "…", "slide": "path/to/slide.jpg", "source": "S14 Excitable Cells · slide 30",
     "pq": "practice question (optional)", "pa": "practice answer (optional)",
     "supplemental": "only when not from her slides: what it is and where from",
     "tags": ["blk::PHYS-E5", "lec::S14", "ba::gap"]}
  ]
}
The file uses the classic package format that every current Anki (desktop, AnkiMobile,
AnkiDroid) imports. Note types have fixed ids, so every export reuses the same two types.
"""
import hashlib, json, os, sqlite3, sys, tempfile, time, zipfile, html

CSS = """.card{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:19px;line-height:1.5;color:#3b2f2a;background:#fbf6f0;text-align:left;padding:8px}
.front{font-size:20px}
.cloze{font-weight:700;color:#a4552f}
hr#answer{border:none;border-top:2px dashed #d9c7b8;margin:14px 0}
.ans{font-size:20px;font-weight:600;margin-bottom:8px}
.box{border:1px solid #e5d6c8;border-radius:14px;padding:10px 12px;margin:10px 0;background:#fffaf5}
.pill{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.06em;color:#7a5b4b;background:#f1e4d8;border-radius:999px;padding:1px 9px;margin-bottom:6px}
.box img{max-width:100%;height:auto;border-radius:8px;display:block}
.src{font-size:13px;color:#8b7466;margin-top:6px}
.supp{font-size:13px;color:#8a5a00;background:#fff3d6;border-radius:8px;padding:4px 8px;margin-top:6px}
.hint{color:#a4552f;font-weight:600}
.nightMode .card,.card.nightMode,.night_mode .card{color:#efe6df;background:#26201d}
.nightMode .box,.night_mode .box{background:#2f2824;border-color:#4a3f38}
.nightMode .pill,.night_mode .pill{background:#43372f;color:#e7d3c3}
.nightMode .cloze,.night_mode .cloze,.nightMode .hint,.night_mode .hint{color:#f0a37c}
.nightMode .src,.night_mode .src{color:#bba596}
.nightMode .supp,.night_mode .supp{background:#4a3a14;color:#ffd98a}
"""

SECTIONS = """{{#Why}}<div class="box"><span class="pill">WHY</span><div>{{Why}}</div></div>{{/Why}}
{{#Slide}}<div class="box"><span class="pill">SLIDE</span>{{Slide}}<div class="src">{{Source}}</div></div>{{/Slide}}
{{^Slide}}{{#Source}}<div class="src">{{Source}}</div>{{/Source}}{{/Slide}}
{{#Not from your slides}}<div class="supp">† Not from your slides: {{Not from your slides}}</div>{{/Not from your slides}}
{{#Practice question}}<div class="box"><span class="pill">PRACTICE</span><div class="hint">{{hint:Practice question}}</div>{{#Practice answer}}<div class="hint">{{hint:Practice answer}}</div>{{/Practice answer}}</div>{{/Practice question}}"""

EXTRA = ["Why", "Slide", "Source", "Not from your slides", "Practice question", "Practice answer", "Card ID"]
BASIC_ID, CLOZE_ID = 1716000000101, 1716000000102  # fixed: never change


def model(mid, name, kind, fields, qfmt, afmt, req):
    return {"id": mid, "name": name, "type": kind, "mod": int(time.time()), "usn": -1, "sortf": 0, "did": None,
            "tmpls": [{"name": "Card 1", "ord": 0, "qfmt": qfmt, "afmt": afmt, "bqfmt": "", "bafmt": "", "did": None, "bfont": "", "bsize": 0}],
            "flds": [{"name": f, "ord": i, "sticky": False, "rtl": False, "font": "Arial", "size": 20, "media": []} for i, f in enumerate(fields)],
            "css": CSS, "latexPre": "\\documentclass[12pt]{article}\n\\special{papersize=3in,5in}\n\\usepackage[utf8]{inputenc}\n\\usepackage{amssymb,amsmath}\n\\pagestyle{empty}\n\\setlength{\\parindent}{0in}\n\\begin{document}\n",
            "latexPost": "\\end{document}", "latexsvg": False, "req": req, "tags": [], "vers": []}


BASIC = model(BASIC_ID, "Study Block Card", 0, ["Front", "Back"] + EXTRA,
              '<div class="front">{{Front}}</div>',
              '<div class="front">{{Front}}</div><hr id="answer"><div class="ans">{{Back}}</div>' + SECTIONS,
              [[0, "any", [0]]])
CLOZE = model(CLOZE_ID, "Study Block Cloze", 1, ["Text"] + EXTRA,
              '<div class="front">{{cloze:Text}}</div>',
              '<div class="front">{{cloze:Text}}</div><hr id="answer">' + SECTIONS,
              [[0, "any", [0]]])

DCONF = {"1": {"id": 1, "name": "Default", "mod": 0, "usn": 0, "maxTaken": 60, "autoplay": True, "timer": 0, "replayq": True, "dyn": False,
               "new": {"bury": True, "delays": [1, 10], "initialFactor": 2500, "ints": [1, 4, 7], "order": 1, "perDay": 20, "separate": True},
               "lapse": {"delays": [10], "leechAction": 0, "leechFails": 8, "minInt": 1, "mult": 0},
               "rev": {"bury": True, "ease4": 1.3, "fuzz": 0.05, "ivlFct": 1, "maxIvl": 36500, "minSpace": 1, "perDay": 200}}}


def deck_json(did, name):
    return {"id": did, "name": name, "mod": int(time.time()), "usn": -1, "lrnToday": [0, 0], "revToday": [0, 0], "newToday": [0, 0],
            "timeToday": [0, 0], "collapsed": False, "browserCollapsed": False, "desc": "", "dyn": 0, "conf": 1, "extendNew": 0, "extendRev": 0}


def stable_int(s, lo=1 << 40):
    return lo + int(hashlib.sha256(s.encode()).hexdigest()[:12], 16) % (1 << 40)


def guid_for(card_id):
    return "ba" + hashlib.sha256(("block-anki:" + card_id).encode()).hexdigest()[:16]


def clozes(text):
    import re
    nums = sorted({int(n) for n in re.findall(r"\{\{c(\d+)::", text)})
    return nums or [1]


def strip(s):
    import re
    return html.unescape(re.sub(r"<[^>]+>", " ", s or "")).strip()


def build(spec, out):
    deck = spec["deck"]; did = stable_int("deck:" + deck)
    media, files = {}, []
    tmp = tempfile.mkdtemp()
    db = sqlite3.connect(os.path.join(tmp, "collection.anki2"))
    db.executescript("""
CREATE TABLE col (id integer primary key, crt integer not null, mod integer not null, scm integer not null, ver integer not null, dty integer not null, usn integer not null, ls integer not null, conf text not null, models text not null, decks text not null, dconf text not null, tags text not null);
CREATE TABLE notes (id integer primary key, guid text not null, mid integer not null, mod integer not null, usn integer not null, tags text not null, flds text not null, sfld integer not null, csum integer not null, flags integer not null, data text not null);
CREATE TABLE cards (id integer primary key, nid integer not null, did integer not null, ord integer not null, mod integer not null, usn integer not null, type integer not null, queue integer not null, due integer not null, ivl integer not null, factor integer not null, reps integer not null, lapses integer not null, left integer not null, odue integer not null, odid integer not null, flags integer not null, data text not null);
CREATE TABLE revlog (id integer primary key, cid integer not null, usn integer not null, ease integer not null, ivl integer not null, lastIvl integer not null, factor integer not null, time integer not null, type integer not null);
CREATE TABLE graves (usn integer not null, oid integer not null, type integer not null);
CREATE INDEX ix_notes_usn on notes (usn); CREATE INDEX ix_cards_usn on cards (usn); CREATE INDEX ix_revlog_usn on revlog (usn);
CREATE INDEX ix_cards_nid on cards (nid); CREATE INDEX ix_cards_sched on cards (did, queue, due); CREATE INDEX ix_revlog_cid on revlog (cid); CREATE INDEX ix_notes_csum on notes (csum);""")
    now = int(time.time())
    decks = {"1": deck_json(1, "Default"), str(did): deck_json(did, deck)}
    conf = {"activeDecks": [1], "curDeck": 1, "newSpread": 0, "collapseTime": 1200, "timeLim": 0, "estTimes": True, "dueCounts": True, "curModel": None, "nextPos": 1, "sortType": "noteFld", "sortBackwards": False, "addToCur": True}
    db.execute("INSERT INTO col VALUES (1,?,?,?,11,0,0,0,?,?,?,?,?)", (now - 86400, now * 1000, now * 1000, json.dumps(conf),
               json.dumps({str(BASIC_ID): BASIC, str(CLOZE_ID): CLOZE}), json.dumps(decks), json.dumps(DCONF), "{}"))
    seen = set()
    for pos, c in enumerate(spec["cards"]):
        cid = c["id"]
        if cid in seen: raise SystemExit("duplicate card id: " + cid)
        seen.add(cid)
        img = ""
        if c.get("slide"):
            path = c["slide"]
            if not os.path.isfile(path): raise SystemExit("slide image not found: " + path)
            ext = os.path.splitext(path)[1].lower() or ".jpg"
            name = "ba_" + hashlib.sha256(open(path, "rb").read()).hexdigest()[:16] + ext
            if name not in media.values():
                media[str(len(media))] = name; files.append(path)
            img = '<img src="%s">' % name
        extra = [c.get("why", ""), img, c.get("source", ""), c.get("supplemental", ""), c.get("pq", ""), c.get("pa", ""), cid]
        kind = c.get("type", "basic")
        if kind == "cloze":
            if "{{c" not in c.get("text", ""): raise SystemExit("cloze card without {{c1::…}}: " + cid)
            mid, flds, ords = CLOZE_ID, [c["text"]] + extra, [n - 1 for n in clozes(c["text"])]
        else:
            if not c.get("front") or not c.get("back"): raise SystemExit("basic card needs front and back: " + cid)
            mid, flds, ords = BASIC_ID, [c["front"], c["back"]] + extra, [0]
        nid = stable_int("note:" + cid)
        sf = strip(flds[0]); csum = int(hashlib.sha1(sf.encode()).hexdigest()[:8], 16)
        tags = " " + " ".join(t.replace(" ", "_") for t in c.get("tags", [])) + " "
        db.execute("INSERT INTO notes VALUES (?,?,?,?,?,?,?,?,?,0,'')", (nid, guid_for(cid), mid, now, -1, tags, "\x1f".join(flds), sf, csum))
        for o in ords:
            db.execute("INSERT INTO cards VALUES (?,?,?,?,?,-1,0,0,?,0,0,0,0,0,0,0,0,'')", (stable_int("card:%s:%d" % (cid, o)), nid, did, o, now, pos + 1))
    db.commit(); db.close()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(tmp, "collection.anki2"), "collection.anki2")
        z.writestr("media", json.dumps(media))
        for k, path in zip(media.keys(), files): z.write(path, k)
    return len(seen), len(media)


if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    n, m = build(json.load(open(sys.argv[1])), sys.argv[2])
    print("wrote %s: %d notes, %d images" % (sys.argv[2], n, m))
