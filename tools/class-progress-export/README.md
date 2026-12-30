# Class progress export

Exports the course for offline/local use, organized by syllabus unit instead
of by date, plus a small per-class HTML progress dashboard.

| File | What it is |
|---|---|
| `build.py` | Copies each referenced `units/<unit>/` folder and renders `grade7-progress.html` / `grade8-progress.html` + a `README.md` index |

## Build

```
python -I tools/class-progress-export/build.py                # default out: ~/Downloads/2027_IE_ME/python-a-by-unit
python -I tools/class-progress-export/build.py --out DIR       # write elsewhere
```

The script only writes to the output folder (default outside the repo, under
`~/Downloads/`); it never modifies `units/`. It replaces the earlier
date-named export folders with one folder per unit, matching the repo's own
`u<N>-<name>/` naming (`units/README.md`).

The meeting list (dates, unit, files, starting status) is hand-maintained at
the top of `build.py` from `course-map.md` / `class-progress.md` — update
both when the plan changes, then re-run the script.

Each generated dashboard is edited independently per class from then on
(status, actual-taught date, notes are typed directly into the HTML and
autosaved to that browser's `localStorage`); the permanent record stays
`class-progress.md` in this repository.
