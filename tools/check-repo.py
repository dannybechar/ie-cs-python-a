"""Repo consistency check. Usage:  python -I tools/check-repo.py   (run from the repo root)

Errors (exit 1):  Reference .py that does not compile; a lesson without teacher notes / lesson page / HTML twin / slide PDF
                  (a notes file whose first line says "Addendum", or whose body says "Shares meeting with", is exempt from
                  needing its own slide PDF and is not counted as a separate meeting);
                  course-map meeting log not 31 rows of 90 min; manifest rows whose extract is missing.
Warnings:         Starter .py that does not compile (some are broken on purpose); lesson notes without a
                  recognisable Duration line.
Nothing is written to disk (compile() only, no __pycache__).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors, warnings = [], []


def check_python():
    n = 0
    for f in sorted((ROOT / "units").rglob("*.py")):
        n += 1
        try:
            compile(f.read_text(encoding="utf-8"), str(f), "exec")
        except SyntaxError as e:
            msg = "%s: %s (line %s)" % (f.relative_to(ROOT).as_posix(), e.msg, e.lineno)
            (warnings if "_Starter" in f.name or f.parent.name == "exercises" else errors).append("python: " + msg)
    return n


def check_meetings():
    """Every lesson: teacher notes, student lesson page, its HTML twin and (except an addendum) the slide PDF."""
    n = 0
    for unit in sorted((ROOT / "units").glob("u[0-9]*")):
        notes = sorted((unit / "teacher").glob("L*-notes.md"))
        if not notes:
            errors.append("%s: no lesson notes" % unit.name)
        for note in notes:
            stem = note.name[: -len("-notes.md")]
            text = note.read_text(encoding="utf-8")
            addendum = "Addendum" in text.splitlines()[0]
            shares_meeting = "Shares meeting with" in text
            needs = ["lessons/%s.md" % stem, "lessons/%s.html" % stem]
            if not addendum and not shares_meeting:
                n += 1
                needs.append("lessons/%s/slides-he.pdf" % stem)
            for need in needs:
                if not (unit / need).exists():
                    errors.append("%s: missing %s" % (unit.name, need))
            if not re.search(r"(?i)duration", text):
                warnings.append("%s/%s: no Duration line" % (unit.name, note.name))
        for page in sorted((unit / "lessons").glob("L*.md")):
            if not (unit / "teacher" / (page.stem + "-notes.md")).exists():
                errors.append("%s: lesson page %s has no teacher notes" % (unit.name, page.name))
    return n


def check_course_map(meetings):
    text = (ROOT / "course-map.md").read_text(encoding="utf-8")
    log = text.split("## Meeting log", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\|\s*(\d)\s*\|\s*([\d.]+)[^|]*\|\s*(\d+)\s*\|", log, re.M)
    if len(rows) != meetings:
        errors.append("course-map: %d meeting-log rows, %d meetings built" % (len(rows), meetings))
    bad = [r[1] for r in rows if r[2] != "90"]
    if bad:
        errors.append("course-map: meetings not 90 min: %s" % ", ".join(bad))
    return len(rows)


def check_manifest():
    mf = ROOT / "docs" / "ministry-program" / "manifest.json"
    if not mf.exists():
        errors.append("manifest.json missing")
        return 0
    rows = json.loads(mf.read_text(encoding="utf-8"))
    for r in rows:
        if r.get("extract") and not (mf.parent / r["extract"]).exists():
            errors.append("manifest: missing extract %s" % r["extract"])
        if r["status"] not in ("ok", "ocr"):
            errors.append("manifest: %s has status %s" % (r["name"], r["status"]))
    return len(rows)


if __name__ == "__main__":
    py = check_python()
    meetings = check_meetings()
    rows = check_course_map(meetings)
    files = check_manifest()
    print("python files: %d | meetings: %d | course-map rows: %d | manifest files: %d" % (py, meetings, rows, files))
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)
