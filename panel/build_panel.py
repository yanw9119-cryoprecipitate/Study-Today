#!/usr/bin/env python3
"""Build index.html for StudyToday from content/ using panel/panel_template.html.

content/<unit>/ is one unit (e.g. content/tt2/, content/cp1/); each has:
content/<unit>/panel-config.json   unit name, prefix, weeks (number + topic), assessments, exam format
content/week-N/notes.html   week study document (HTML fragment)
content/week-N/questions.html  question bank with answers (HTML fragment; wrap answers in <details>)
content/week-N/flashcards.csv  front,back
content/week-N/audio.txt    audio recap script
content/week-N/glossary.csv term,definition
content/exam/exam.html      interactive past-exam file (embedded as the Exam Week page)
content/assessment-*/page.html  assessment planning pages
panel-config.json assessments may add "due_date": "YYYY-MM-DD" (used by the Planner countdowns);
  without it the build guesses a date from the "due" text (e.g. "Fri 9 Apr 2027", "Week 7 Monday").
comms/*.md   coordination messages between unit chats and the coordinator (see COMMS.md);
  shown on the Coordination page.
panel/calendar.json  CQUniversity term dates (census, mid-term break, exams) and Victorian public holidays;
  used by the Term planner, the Calendar page and "Add to calendar". Edit it when CQU publishes final dates.
Missing files show a placeholder.  Run:  python3 panel/build_panel.py
"""
import csv, datetime, glob, hashlib, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

def rd(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

def rows(p):
    t = rd(p)
    return [r for r in csv.reader(t.splitlines()) if len(r) >= 2 and any(r)] if t else []

MONTHS = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
DAYS = {d: i for i, d in enumerate("mon tue wed thu fri sat sun".split())}

def guess_due(text, weeks):
    """Best-effort ISO date from free text such as 'Fri 9 Apr 2027' or 'Week 7 Monday'."""
    t = text.lower()
    m = re.search(r"(\d{1,2})(?:\s*-\s*\d{1,2})?\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{4})", t)
    if m:
        try:
            return datetime.date(int(m.group(3)), MONTHS[m.group(2)], int(m.group(1))).isoformat()
        except ValueError:
            pass
    m = re.search(r"week\s+(\d+)(?:\s*,)?\s*(mon|tue|wed|thu|fri|sat|sun)?", t)
    if m:
        start = next((w.get("dates") for w in weeks if w.get("n") == int(m.group(1))), "")
        if re.match(r"\d{4}-\d{2}-\d{2}$", start or ""):
            d = datetime.date.fromisoformat(start)
            return (d + datetime.timedelta(days=DAYS.get(m.group(2) or "mon", 0))).isoformat()
    return ""

def build_comms(folder):
    """Parse comms/*.md: a '---' header of 'key: value' lines, then the body. See COMMS.md."""
    msgs = []
    for p in sorted(glob.glob(os.path.join(folder, "*.md"))):
        name = os.path.basename(p)
        if name.upper() in ("README.MD", "TEMPLATE.MD"):
            continue
        t = rd(p).replace("\r\n", "\n")
        meta, body = {}, t
        m = re.match(r"---\n(.*?)\n---\n?(.*)", t, re.S)
        if m:
            body = m.group(2)
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    v = v.strip()
                    if len(v) > 1 and v[0] == v[-1] == '"':
                        v = v[1:-1]
                    meta[k.strip().lower()] = v
        meta["id"] = name[:-3]
        meta["body"] = body.strip()
        msgs.append(meta)
    msgs.sort(key=lambda x: (x.get("date", ""), x["id"]))
    return msgs

def build_unit(uid, C):
    cfg = json.loads(rd(os.path.join(C, "panel-config.json")) or "{}")
    weeks = []
    for w in cfg.get("weeks", []):
        d = os.path.join(C, "week-%d" % w["n"])
        weeks.append({
            "n": w["n"], "topic": w["topic"], "dates": w.get("dates", ""),
            "notes": rd(os.path.join(d, "notes.html")),
            "questions": rd(os.path.join(d, "questions.html")),
            "cards": rows(os.path.join(d, "flashcards.csv")),
            "audio": rd(os.path.join(d, "audio.txt")),
            "glossary": rows(os.path.join(d, "glossary.csv")),
        })
    for a in cfg.get("assessments", []):
        a["due_date"] = a.get("due_date") or guess_due(a.get("due", ""), cfg.get("weeks", []))
    assess = []
    for d in sorted(glob.glob(os.path.join(C, "assessment-*"))):
        assess.append({"name": os.path.basename(d)[11:].replace("-", " ").title(),
                       "html": rd(os.path.join(d, "page.html"))})
    data = {"cfg": cfg, "weeks": weeks, "assess": assess,
            "exam": rd(os.path.join(C, "exam", "exam.html"))}
    data["id"] = uid
    return data

units = []
for d in sorted(glob.glob(os.path.join(CONTENT, "*", "panel-config.json"))):
    uid = os.path.basename(os.path.dirname(d))
    units.append(build_unit(uid, os.path.dirname(d)))
# Units in the term that have no study project yet: panel/planned_units.json lists them so Home and the
# Term planner show every unit. Shape: [{"id":"xyz","prefix":"XYZ","unit":"Name (CODE)","assessments":[{"name":..,"due":..,"due_date":..}],"weeks":[]}]
have = {u["id"] for u in units}
for pu in json.loads(rd(os.path.join(ROOT, "panel", "planned_units.json")) or "[]"):
    if pu["id"] in have:
        continue
    cfg = {"unit": pu.get("unit", pu["id"]), "prefix": pu.get("prefix", pu["id"].upper()), "weeks": pu.get("weeks", []),
           "assessments": pu.get("assessments", [])}
    for a in cfg["assessments"]:
        a["due_date"] = a.get("due_date") or guess_due(a.get("due", ""), cfg["weeks"])
    wk = [{"n": w["n"], "topic": w.get("topic", ""), "dates": w.get("dates", ""), "notes": "", "questions": "", "cards": [], "audio": "", "glossary": []} for w in cfg["weeks"]]
    units.append({"cfg": cfg, "weeks": wk, "assess": [], "exam": "", "id": pu["id"], "planned": True})
data = {"units": units, "comms": build_comms(os.path.join(ROOT, "comms")),
        "cal": json.loads(rd(os.path.join(ROOT, "panel", "calendar.json")) or "{}"),
        "version": (rd(os.path.join(ROOT, "VERSION")) or "1.0.0").strip(),
        "files": sorted(os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/") for dp, _, fs in os.walk(CONTENT) for f in fs if f.lower().endswith((".html", ".csv", ".txt", ".json", ".png", ".jpg", ".jpeg", ".svg", ".mp3", ".m4a")))
                 + sorted(os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/") for dp, _, fs in os.walk(os.path.join(ROOT, "comms", "img")) for f in fs if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".svg")))}
data["filesMB"] = round(sum(os.path.getsize(os.path.join(ROOT, f)) for f in data["files"] if os.path.exists(os.path.join(ROOT, f))) / 1048576, 1)
tpl = rd(os.path.join(ROOT, "panel", "panel_template.html"))
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
# Build id: changes whenever the content or the template changes, so the app's update badge
# notices every rebuild (unit pushes often keep the same version number).
build = hashlib.sha1((tpl + blob).encode("utf-8")).hexdigest()[:8]
out = tpl.replace("/*__DATA__*/null", blob).replace("__VERSION__", data["version"]) \
         .replace("__BUILD__", build).replace("__TITLE__", "StudyToday")
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("built index.html", len(out), "bytes;", len(units), "unit(s)")

# Search index for week documents that load from separate files (e.g. week-N/doc.html shown in an iframe):
# search/<unit>.json = [[week, "notes", plain text], ...]. The app fetches it on the first search only,
# so index.html stays small.  Images and scripts are dropped; only the text is kept.
def plain(h):
    h = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<[^>]+>", " ", h)
    h = h.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&#39;", "'").replace("&quot;", '"')
    return re.sub(r"\s+", " ", h).strip()
os.makedirs(os.path.join(ROOT, "search"), exist_ok=True)
for u in units:
    rows = []
    for w in u["cfg"].get("weeks", []):
        for fn in sorted(glob.glob(os.path.join(CONTENT, u["id"], "week-%d" % w["n"], "*.html"))):
            if os.path.basename(fn) in ("notes.html", "questions.html"):
                continue
            t = plain(rd(fn) or "")
            if t:
                rows.append([w["n"], "notes", t])
    path = os.path.join(ROOT, "search", u["id"] + ".json")
    if rows:
        open(path, "w", encoding="utf-8").write(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))
    elif os.path.exists(path):
        os.remove(path)

