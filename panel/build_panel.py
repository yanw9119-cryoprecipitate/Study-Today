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
Missing files show a placeholder.  Run:  python3 panel/build_panel.py
"""
import csv, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

def rd(p):
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

def rows(p):
    t = rd(p)
    return [r for r in csv.reader(t.splitlines()) if len(r) >= 2 and any(r)] if t else []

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
data = {"units": units, "version": (rd(os.path.join(ROOT, "VERSION")) or "1.0.0").strip()}
tpl = rd(os.path.join(ROOT, "panel", "panel_template.html"))
blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
out = tpl.replace("/*__DATA__*/null", blob).replace("__VERSION__", data["version"]) \
         .replace("__TITLE__", "StudyToday")
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("built index.html", len(out), "bytes;", len(units), "unit(s)")
