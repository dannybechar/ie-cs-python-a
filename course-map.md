# Grade 7 course map — Python A

Official numbering and hours from [`docs/ministry-source/python-a.pdf`](docs/ministry-source/python-a.pdf) (hours table, pp. 3–5).
Full framing strategy: [`docs/annual-strategy.md`](docs/annual-strategy.md).
Content authority: the ministry Classroom program, indexed in [`docs/ministry-program/`](docs/ministry-program/README.md); this file's hours still come from the PDF above.

## Time budget

1 academic hour = 45 minutes, so the course is 60 hours = **2,700 minutes** = 30 double meetings of 90 minutes.
Minutes are written as **total (theory / practice)**. "Planned" counts only meetings that are built in the repo.

Status: ✅ built and approved by the teacher · 🔶 built, awaiting teacher approval · ⚠️ partly built · ❌ / ⏳ not built yet.

| # | Unit | Official hours (T/P) | Official minutes (T/P) | Meetings | Planned minutes (T/P) | Remaining | Built |
|---|---|---:|---:|---:|---:|---:|---|
| 0 | [Environment Setup](units/u0-environment-setup) — *school addition* | — | — | 1 | 90 (0 / 90) | *+90 outside the budget* | ✅ 1/1 |
| 1 | [Introduction to Python](units/u1-introduction-python) | 2 (1 / 1) | 90 (45 / 45) | 1 | 90 (45 / 45) | 0 | ✅ 1/1 |
| 2 | [Turtle & Graphics](units/u2-turtle-graphics) | 6 (1 / 5) | 270 (45 / 225) | 3 | 270 (45 / 225) | 0 | ✅ 3/3 |
| 3 | [Variables, Input/Output & Arithmetic](units/u3-variables-io-arithmetic) | 4 (1 / 3) | 180 (45 / 135) | 2 | 180 (45 / 135) | 0 | ✅ 2/2 |
| 4 | [Conditional Execution](units/u4-conditional-execution) | 6 (2 / 4) | 270 (90 / 180) | 3 (4 lesson pages: 4.1+4.2 share meeting 1) | 270 (90 / 180) | 0 | ✅ 3/3 |
| 5 | [Repetition and Loops](units/u5-loops) | 8 (2 / 6) | 360 (90 / 270) | 4 | 360 (90 / 270) | 0 | ✅ 4/4 |
| 6 | [Strings](units/u6-strings) | 8 (2 / 6) | 360 (90 / 270) | 4 | 360 (90 / 270) | 0 | ✅ 4/4 |
| 7 | [Algorithmic Problems](units/u7-algorithmic-problems) | 6 (1 / 5) | 270 (45 / 225) | 3 | 270 (45 / 225) | 0 | ✅ 3/3 |
| 8 | [Functions with Parameters](units/u8-functions-parameters) | 8 (2 / 6) | 360 (90 / 270) | 4 | 360 (90 / 270) | 0 | ✅ 4/4 |
| 9 | [Event-Driven Programming](units/u9-event-driven-programming) | 12 (4 / 8) | 540 (180 / 360) | 6 | 540 (180 / 360) | 0 | ✅ 6/6 |
|  | **TOTAL (units 1–9)** | **60 (16 / 44)** | **2,700 (720 / 1,980)** | **30** | **2,700 (720 / 1,980)** | **0** | **30/30 meetings built** |

Unit 0 is a school addition outside the official 60 hours: one lab meeting
to install and check the environment before Unit 1 (it covers Chapter 1
goals 1–2, "install" and "run the working environment"). With it, the
year is 31 meetings.

**Theory vs. practice:** every built unit matches its official theory / practice split.

## Deadline and pace

- **Deadline:** the Ministry's Python A exam (בחינת מפמ"ר) is **Monday 15 Mar 2027** (focus document [`focus-python-a-tashpaz-he.pdf`](docs/ministry-source/focus-python-a-tashpaz-he.pdf)). The earlier estimate of May 2027 is obsolete.
- **Format, confirmed by the teacher 2026-12-30:** the real exam is **90 minutes**, with an **open syntax reference sheet (דף עזר) permitted**. R1 and R2 stay 45-minute half-exams by deliberate design (not a full-length simulation — see the 14 Mar row below), and the teacher chose to keep the aids sheet's first use at the 14 Mar meeting rather than move it earlier so a rehearsal could use it; the aids sheet itself is now built: [`units/u5-loops/assessment/exam-aids-sheet-he.html`](units/u5-loops/assessment/exam-aids-sheet-he.html).
- **Approved plan:** [`docs/plan-to-mafmar-2027-03-15.md`](docs/plan-to-mafmar-2027-03-15.md): 16 Sundays from 22 Nov to 14 Mar, only 6 Dec skipped. **Re-planned 30 Dec 2026** after 4.1/4.2 split into two meetings; briefly thought to need 15 meetings (27 Dec assumed lost), **corrected the same day** once it turned out 4.3 was taught on 27 Dec after all — P4 onward shifts one week earlier instead, and 14 Mar is now a free Sunday before the exam. 9 meetings of new material (3.2 on Nov 22 included), then tests, gap closing and two half-length rehearsals.
- **Exam scope:** chapters 1–5 and 7, without `not`, `while`, nested loops, strings, random numbers, `global`, or parameters. Exam-first order is now the **Schedule** below: before 15 Mar only 3.2, 4.1–4.4, 5.1–5.2, 7.1–7.2 and exam-scope functions (8.2 trimmed) are taught; meetings 5.3, 5.4, 6.1–6.4, 7.3, 8.1, 8.3, 8.4 and 9.1–9.6 come after the exam. **Correction, 30 Dec 2026 (later the same day):** Turtle combined with conditions/loops/algorithms **is** examined after all — see the coverage-gap row below for how this is handled without changing any lesson. **Decided 30 Dec 2026, same day (review follow-up):** `not` stays a scored item on Q2/T1/T2/R1/R2 despite the focus PDF excluding it — a deliberate teacher choice, not an error to fix; Turtle question combinations were checked against this exclusion list and are all clean (T2 Q12 with `for`/`range`, R1 Q10 with `if`/`elif`/`else`/`and`, R2 Q10 with no-parameter functions — none cross `not`/`while`/nested-loops/strings/random/params/events).
- **After the exam:** 16 meetings for **11 confirmed teaching Sundays** (21/28 Mar, 4/11 Apr, then 2/9/16/23/30 May, 6/13 Jun — verified 2026-12-30 against the Ministry's published תשפ"ז calendar; Passover break is actually 13–28 Apr, not the earlier 11–25 Apr guess, and the 27 Jun Sunday is already inside the middle-school summer break starting 21 Jun). **Corrected 30 Dec 2026, same day (review follow-up):** **20 Jun is not a normal teaching day** (end-of-year ceremony/logistics risk, confirmed by the teacher) — dropped from the count; was 12 Sundays, now 11. Mapping below updated accordingly.
- **Check after every lesson:** the plan's meeting for that Sunday was taught. The flex slot has been used twice over (3.2's move, the 4.1/4.2 split); 14 Mar is currently free and can absorb one more lost Sunday, or be spent deliberately (not yet decided).

## Open coverage gaps

Official topics that no planned meeting fully covers yet. Details are in each unit's `unit-strategy.md`, under "Official topics and hours".

| Unit | Gap | Fix to plan |
|---|---|---|
| 4, 5, 7, 8 | **Turtle combined with conditions/loops/algorithms/functions is on the mafmar exam** (corrected 30 Dec 2026 — it was first assumed excluded; the teacher has since confirmed it is examined), but it is deliberately **not taught in the lessons** before 15 Mar (4.4, 5.1, 5.2, 7.1, 7.2, the exam-scope functions meeting all stay Turtle-free, same as built) | Not a lesson change: added Turtle-combined practice to the review meetings instead, reusing tasks that already existed but were unused while Turtle was deferred — a Station 3 in P10's mixed lab (`units/u5-loops/teacher/p10-mixed-lab-notes.md`, reusing `u4-conditional-execution/exercises/Shapes_*.py` for condition+Turtle, `u5-loops/lessons/L02-range-with-step.md`'s polygon/spiral/star for loop+Turtle, and `u8-functions-parameters/teacher/solutions/Modules_Reference.py`'s house for function+Turtle); a trace/predict Turtle question added to T2, R1 and R2 (no live computer, so predict-the-output rather than write-and-run); and P11's gap-closing stub now mandates a Turtle-combined station regardless of T2 results, since this gap is certain, not just a possible weak topic. Random numbers (ch.7) are a separate, smaller gap, still deferred post-exam — not requested to fix |
| 4, 5, 7, 8 (random only) | Random numbers combined with algorithms (ch.7) remain deliberately not taught before the exam — unaffected by the Turtle correction above, since nothing has indicated this is examined | Deferred to a post-exam refresher; schedule after 15 Mar — not done yet |
| 7 | 7.1's Task 3 (`count_digits()`) depends on Unit 6 string iteration (`for char in text`, `.isnumeric()`) — forward reference not usable in the exam-first order since Unit 6 is post-exam. Dropped from the 2026-12-30 P7 re-plan, not merely trimmed | Kept as a take-home extra in `Counters_Reference.py`; revisit once Unit 6 is actually taught, post-exam |
| 7 | 7.2's ministry donations task used a `while` loop with a sentinel — `while` is Unit 5.3, post-exam. Rebuilt as a `for`-loop filter for the 2026-12-30 P8 re-plan; 7.2's `text.count(ch)` closing note also dropped (Unit 6 forward reference) | Original `while` version kept as `donations_while()` in `Accumulators_Reference.py`; revisit combining `while` + accumulator once Unit 5.3 is actually taught, post-exam |
| — | T2 (P10) and the R1/R2 rehearsals (P12/P13) were meant to reuse a real past ministry exam if one fits the exam-first scope. Checked `docs/ministry-source/exam-index-python-a-he.pdf` 2026-12-30: it is only a list of links to past exams hosted externally, not an exam itself, and the links aren't reachable from this repo | Built T2 as a mock exam in a similar format instead (see `t2-test-key-he.md`); re-check this file (or ask the owner for a downloaded past exam) before building R1/R2 |

Ministry alignment (2026-11-13): the ministry Classroom program is the content authority, see [`docs/ministry-program/`](docs/ministry-program/README.md). All units' notes, briefs and code were aligned (`audit-summary.md`, `traceability.md` section 4); official minutes per unit and 90 minutes per meeting are unchanged. **Debt:** the slide decks and printed lab sheets still show the pre-alignment content: [`deck-sheet-backlog.md`](docs/ministry-program/deck-sheet-backlog.md). Units 0-2 changes live in addendum files because those classes are already taught (Unit 2 addendum = 45 min outside the official minutes).

## Schedule

Exam-first order, approved 18 Nov 2026: [`docs/plan-to-mafmar-2027-03-15.md`](docs/plan-to-mafmar-2027-03-15.md). Live status per class is in [`class-progress.md`](class-progress.md). Status: ✅ taught · ▶ next · ⏳ planned. Built: ✅ ready · ✂ built but must be trimmed to the exam scope · ❌ to build.

### Taught so far

| Meeting | Content | Date |
|---|---|---|
| 0.1 Environment Setup | Install, check, save | Oct 4, 2026 |
| 1.1 Introduction to Python | First program: print, comments, first function | Oct 11, 2026 |
| 2.1–2.3 Turtle & Graphics | Turtle library, pen and shape, geometry challenge | Oct 18 – Nov 1, 2026 |
| Unit 2 written test | Turtle basics | Grade 8 Oct 29, Grade 7 Nov 6 |
| 3.1 Variables, Input/Output & Arithmetic | Variables, types, input, friendly output | Nov 8, 2026 ✅ |

3.2 was **not** taught on Nov 15 (teacher's correction, 18 Nov); it moves to Nov 22 together with the Q1 quiz. Both grades follow the same schedule.

### Before the exam: P1–P13 (Sundays, only 6 Dec skipped)

Re-planned 30 Dec 2026 after 4.1/4.2 took two meetings instead of one; briefly thought to need a second re-plan for a lost 27 Dec meeting, corrected the same day once it turned out 4.3 was taught that day — P4 onward shifted one week earlier instead. See `docs/plan-to-mafmar-2027-03-15.md` §2–4 for the detail. Rows to P3 are as taught.

| Plan | Sunday | Content (exam scope only) | Quiz / test | Built | Status |
|---|---|---|---|:---:|:---:|
| P1 | Nov 22 | 3.2 Input/Output & Arithmetic, first teaching of `input()` (lecture only) | | ✅ | ✅ |
| P1b | Nov 29 | Unit 3 review + lab | **Q1** quiz, Unit 3 | ✅ / ✅ Q1 | ✅ |
| P2 | Dec 13 | 4.1 Boolean expressions — comparisons | | ✅ | ✅ |
| P2b | Dec 20 | 4.2 Boolean expressions — `and`/`or`/`not` (connectives) | | ✅ | ✅ |
| P3 | Dec 27 | 4.3 `if`, `if/else`, input filter | | ✅ | ✅ taught |
| P4 | Jan 3 | 4.4 compound conditions, nesting, `elif` (no Turtle part, no `not`) | | ✅ (trimmed, lab rebuilt 2026-12-30) | ▶ |
| P5 | Jan 10 | 5.1 `for` and `range`, loop variable, running total, with 5.2's range-with-a-step folded in | **Q2** quiz, Unit 4 (15 min) | ✅ (retimed, lab/quiz built 2026-12-30) | ⏳ |
| P6 | Jan 17 | Mixed lab: chapters 3, 4, 5 | **T1** test, Units 3–5 (45 min) | ✅ (built 2026-12-30) | ⏳ |
| P7 | Jan 24 | T1 feedback (15 min) + 7.1 counter pattern | | ✅ (retimed, lab built 2026-12-30) | ⏳ |
| P8 | Jan 31 | 7.2 accumulator, average, minimum and maximum | | ✅ (retimed 2026-12-30, no `while`) | ⏳ |
| P9 | Feb 7 | Functions in exam scope: structure, call, no parameters, no return, naming and documentation (new addendum, not 8.2) | **Q3** quiz, Unit 7 (15 min) | ✅ (built 2026-12-30) | ⏳ |
| P10 | Feb 14 | Mixed lab, 3 stations (Unit 7, functions, Turtle combined; Units 3–5 already reviewed for T1) | **T2** test, all chapters incl. Turtle (60 min, mock — see note below) | ✅ (built 2026-12-30, Turtle added same day) | ⏳ |
| P11 | Feb 21 | T2 feedback and gap closing by weak topic (**the former flex slot, reused again**) + a fixed Turtle-combined station | Retake quizzes by topic | 🧩 stub (2026-12-30), except its Turtle station | ⏳ |
| P12 | Feb 28 | Half-exam rehearsal + immediate review, same meeting | **R1**, exam conditions incl. Turtle (45 min, mock) | ✅ (built 2026-12-30, Turtle added same day) | ⏳ |
| P13 | Mar 7 | Half-exam rehearsal + review, same meeting; **no new material** (aids sheet/logistics/quick-fire Q&A moved to 14 Mar below, decided 2026-12-30) | **R2**, exam conditions incl. Turtle (45 min, mock) | ✅ (built 2026-12-30, Turtle added same day) | ⏳ |
| — | Mar 14 | **Final review & logistics meeting** (decided 2026-12-30, using the slot recovered from 27 Dec): aids sheet (דף עזר), exam-day logistics, quick-fire per-chapter Q&A — moved here from P13 so P13 stays just the R2 rehearsal + its own review. No new material. | — | ✅ aids sheet built 2026-12-30 (`units/u5-loops/assessment/exam-aids-sheet-he.html`); logistics/Q&A content still not written | ⏳ |
| — | **Mon Mar 15** | **Mafmar exam** | | | |

The flex slot has been used twice (3.2's move, the 4.1/4.2 split), absorbed above by folding 5.2 into P5 and halving both rehearsals. 27 Dec was briefly thought to be a third loss but was not (4.3 was taught that day); **14 Mar is now free** instead and can absorb one more lost Sunday, or be spent deliberately — not yet decided. A lost Sunday beyond that means cutting a quiz or P11's gap-closing time.

### After the exam: not examined on 15 Mar

16 meetings plus the year-end cumulative test, **11 confirmed teaching Sundays** (verified 2026-12-30 against the Ministry's published תשפ"ז calendar; see **Deadline and pace** above for the exact dates and the Passover-date correction). Five slots must each carry more than one meeting — not a uniform time-shave (a 90-minute double period can't become 67 minutes), but five deliberate, flagged merges (one of them, 6 Jun, a triple merge), same risk category as the 4.1/4.2 squeeze ([[project-lesson-meeting-split-precedent]]).

**Mapping confirmed by the teacher 2026-12-30 ("go ahead with the draft mapping as proposed"). Decks, labs (5Q), homework (3Q) and teacher keys are now built for all 16 lessons below (built 2026-12-30); not yet teacher-reviewed. Re-mapped the same day (review follow-up) once 20 Jun was confirmed not a normal teaching day: 9.6 merged into 13 Jun with 9.5 instead of standing alone on 20 Jun, which is dropped from the schedule.**

**Re-mapped again, 30 Dec 2026, same day (full-year syllabus audit follow-up):** the annual syllabus audit flagged that the year-end cumulative exam (covering all 9 chapters, not just March scope) had no reserved slot. The teacher's decision: use **13 Jun** for it. 9.6 (the capstone game) moves from 13 Jun to **6 Jun**, which becomes a **triple merge** — 9.3 + 9.4 + 9.6 — on the teacher's explicit confirmation despite the time risk (flagged below). 13 Jun becomes 9.5 + the year-end test.

| Sunday | Meeting(s) | Content | Merge rationale / risk | Built |
|---|---|---|---|---|
| 21 Mar | 5.3 | `while`, update, sentinel, `for` vs `while` | standalone | ✅ |
| 28 Mar | 5.4 | Nested loops, rolling execution, Unit 5 checkpoint | standalone | ✅ |
| 4 Apr | 6.1 | `str`, empty string, `len`, indexes | standalone | ✅ |
| 11 Apr | 6.2 | `+` and `*`, `in`, loop over characters | standalone | ✅ |
| *(18, 25 Apr — Passover break, no meeting)* | | | | |
| 2 May | 6.3 + 6.4 | Slicing (full 45/45), then string operations + Unit 6 checkpoint, trimmed; Turtle `write` becomes optional/take-home | **Merge risk: medium** — same squeeze shape as 4.1/4.2, which failed once. Checkpoint depth cut, not just time | ✅ |
| 9 May | 7.3 | Random numbers, simulation, Turtle random walk, Unit 7 checkpoint | standalone | ✅ |
| 16 May | 8.1 + 8.3 | 8.1 (define/call/`main()`) trimmed to a short recap — most of it was already taught pre-exam in the P9 functions-exam-scope addendum; the freed time goes to 8.3 (parameters/arguments), genuinely new | **Merge risk: low** — 8.1's content is largely review, not fresh load, unlike the 4.1/4.2 case | ✅ |
| 23 May | 8.4 | Scope, `global`, Turtle spiral, Unit 8 checkpoint | standalone | ✅ |
| 30 May | 9.1 + 9.2 | 9.1 (event/listener/response vocabulary) trimmed to a short intro folding straight into 9.2's first concrete example, `onclick` on a Turtle | **Merge risk: medium** — 9.1 is conceptually light, but still a genuinely new idea compressed into less time | ✅ |
| 6 Jun | 9.3 + 9.4 + 9.6 | 9.3/9.4 are variations on 9.2's established click-handler pattern (screen clicks, then arrow keys); 9.6 (the final checkpoint/summary game) added here 2026-12-30 to free 13 Jun for the year-end test | **Merge risk: high** — three full 90-minute lessons into one slot (~30 min each instead of 90); 9.6 is the unit's capstone integration (mouse+keyboard+timer together) and genuinely needs synthesis time. Teacher confirmed going ahead at full content anyway (2026-12-30, syllabus-audit follow-up); re-check closely before teaching and be ready to trim live | ✅ |
| 13 Jun | 9.5 + year-end test | Animation with a timer — genuinely different mechanism (not event-driven) — then the reserved slot for the cumulative, all-9-chapter year-end exam | **Merge risk: medium-high** — a full lesson plus a full exam in one 90-minute slot; 9.6 moved out to 6 Jun to make room (2026-12-30, syllabus-audit follow-up). **The exam itself is not yet built** — format, duration and blueprint are a separate decision (see the syllabus-alignment review's §6 for the proposed 100-point blueprint) | ⏳ test not built; 9.5 built |

**8.2 resolved, 30 Dec 2026 (same day, review follow-up):** 8.2's Turtle-specific content (functions without parameters + Turtle, beyond what the P9 addendum already covered) **will not get a post-exam slot** — the teacher decided it isn't required. No slot added; this is a deliberate scope decision, not an open gap. **Designated stand-in, 30 Dec 2026 (full-year syllabus audit follow-up):** 8.1's lab Q5 (`draw_triangle()`/`spin_triangle()`, a no-parameter Turtle building-block function calling another) is the official required coverage item for this objective — not the P9/8.0 addendum alone. See [`teacher/L01-why-functions-lab-key-he.md`](units/u8-functions-parameters/teacher/L01-why-functions-lab-key-he.md).

Meeting numbers 1–31 in the **Meeting log** below stay the repository numbers (file names and unit pages); the teaching order is the tables above.

## Meeting log

One row per built meeting. Minutes come from the **Duration** and **Structure** lines of its lesson notes.

| Unit | Meeting | Minutes | Theory / Practice | Structure | Source | Notes |
|---|---|---:|---:|---|---|---|
| 0 | 0.1 Environment Setup | 90 | 0 / 90 | Lab + Lab | [`L01-install-check-save-notes.md`](units/u0-environment-setup/teacher/L01-install-check-save-notes.md) | Outside the 60 h budget |
| 1 | 1.1 Introduction to Python | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-my-first-program-notes.md`](units/u1-introduction-python/teacher/L01-my-first-program-notes.md) | Slides: NotebookLM deck `m1-slides-he.pdf` (20 slides, 85 min + 5 buffer); notes, brief and code rewritten to match |
| 2 | 2.1 Turtle & Graphics | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-first-moves-notes.md`](units/u2-turtle-graphics/teacher/L01-first-moves-notes.md) | Reviewed by ChatGPT (round 1 fixes applied); slides: `m1-slides-he.pdf` (23 slides, 90 min) |
| 2 | 2.2 Turtle & Graphics | 90 | 0 / 90 | Lab + Lab | [`L02-pen-appearance-and-stamps-notes.md`](units/u2-turtle-graphics/teacher/L02-pen-appearance-and-stamps-notes.md) | Reviewed by ChatGPT (round 1 fixes applied); slides: `m2-slides-he.pdf` (15 slides, 90 min) |
| 2 | 2.3 Turtle & Graphics | 90 | 0 / 90 | Lab + Lab | [`L03-geometry-challenge-notes.md`](units/u2-turtle-graphics/teacher/L03-geometry-challenge-notes.md) | Slides: `m3-slides-he.pdf` (18 slides, 90 min); lab brief converted to Markdown |
| 3 | 3.1 Variables, Input/Output & Arithmetic | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-variables-io-notes.md`](units/u3-variables-io-arithmetic/teacher/L01-variables-io-notes.md) | New; closes the Turtle-variables and compound-output gaps; slides: `m1-slides-he.pdf` (22 slides) |
| 3 | 3.2 Variables, Input/Output & Arithmetic | 90 | 0 / 90 | Lab + Lab | [`L02-from-input-to-result-notes.md`](units/u3-variables-io-arithmetic/teacher/L02-from-input-to-result-notes.md) | Slides: `m2-slides-he.pdf` (22 slides, 90 min; skip 2-3 and 12-13) + `m2-addon-slides-he.pdf` (8 slides); 3-min recap, 8 min first teaching of `input()`, 30-min lab (lab sheet tasks 1 and 3; swap carried to 4.1), Q1 quiz as exit ticket; run of show in `m2-run-of-show-he.md` |
| 4 | 4.1 + 4.2 Conditional Execution (one meeting; comparisons + connectives) | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-comparisons-notes.md`](units/u4-conditional-execution/teacher/L01-comparisons-notes.md) | Inspired by the teacher's raw deck; slides: `m1-slides-he.pdf` (23 slides, 90 min; NotebookLM, patched) |
| 4 | 4.3 Conditional Execution | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-if-else-notes.md`](units/u4-conditional-execution/teacher/L03-if-else-notes.md) | Inspired by the teacher's raw deck; slides: `m2-slides-he.pdf` (25 slides, 90 min; NotebookLM, patched) |
| 4 | 4.4 Conditional Execution | 90 | 0 / 90 | Lab + Lab | [`L04-compound-conditions-notes.md`](units/u4-conditional-execution/teacher/L04-compound-conditions-notes.md) | Unit checkpoint (practical + tracing); slides: `m3-slides-he.pdf` (16 slides, 90 min; NotebookLM, patched) |
| 5 | 5.1 Repetition and Loops | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-for-loops-notes.md`](units/u5-loops/teacher/L01-for-loops-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 5 | 5.2 Repetition and Loops | 90 | 0 / 90 | Lab + Lab | [`L02-range-with-step-notes.md`](units/u5-loops/teacher/L02-range-with-step-notes.md) | From the teacher's raw deck; slides: `m2-slides-he.pdf` (17 slides, 90 min; NotebookLM, patched) |
| 5 | 5.3 Repetition and Loops | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-until-the-job-is-done-notes.md`](units/u5-loops/teacher/L03-until-the-job-is-done-notes.md) | From the teacher's raw deck; slides: `m3-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 5 | 5.4 Repetition and Loops | 90 | 0 / 90 | Lab + Lab | [`L04-loops-inside-loops-notes.md`](units/u5-loops/teacher/L04-loops-inside-loops-notes.md) | Unit checkpoint (practical + theory); slides: `m4-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 6 | 6.1 Strings | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-strings-indexes-notes.md`](units/u6-strings/teacher/L01-strings-indexes-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 6 | 6.2 Strings | 90 | 0 / 90 | Lab + Lab | [`L02-building-messages-notes.md`](units/u6-strings/teacher/L02-building-messages-notes.md) | From the teacher's raw deck; slides: `m2-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 6 | 6.3 Strings | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-cutting-the-message-notes.md`](units/u6-strings/teacher/L03-cutting-the-message-notes.md) | From the teacher's raw deck; slides: `m3-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 6 | 6.4 Strings | 90 | 0 / 90 | Lab + Lab | [`L04-text-tools-notes.md`](units/u6-strings/teacher/L04-text-tools-notes.md) | Unit checkpoint (practical + theory), Turtle `write`; slides: `m4-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 7 | 7.1 Algorithmic Problems | 90 | 0 / 90 | Lab + Lab | [`L01-how-many-times-notes.md`](units/u7-algorithmic-problems/teacher/L01-how-many-times-notes.md) | From the teacher's raw deck (lists replaced); slides: `m1-slides-he.pdf` (17 slides, 90 min; NotebookLM, patched) |
| 7 | 7.2 Algorithmic Problems | 90 | 0 / 90 | Lab + Lab | [`L02-sum-average-and-extremes-notes.md`](units/u7-algorithmic-problems/teacher/L02-sum-average-and-extremes-notes.md) | From the teacher's raw deck (lists replaced); slides: `m2-slides-he.pdf` (19 slides, 90 min; NotebookLM, patched) |
| 7 | 7.3 Algorithmic Problems | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-roll-the-dice-notes.md`](units/u7-algorithmic-problems/teacher/L03-roll-the-dice-notes.md) | Unit checkpoint; Turtle random walk; slides: `m3-slides-he.pdf` (19 slides, 90 min; NotebookLM, patched) |
| 8 | 8.1 Functions with Parameters | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-why-functions-notes.md`](units/u8-functions-parameters/teacher/L01-why-functions-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 8 | 8.2 Functions with Parameters | 90 | 0 / 90 | Lab + Lab | [`L02-building-blocks-notes.md`](units/u8-functions-parameters/teacher/L02-building-blocks-notes.md) | From the teacher's raw deck; slides: `m2-slides-he.pdf` (17 slides, 90 min; NotebookLM, patched) |
| 8 | 8.3 Functions with Parameters | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-send-a-value-notes.md`](units/u8-functions-parameters/teacher/L03-send-a-value-notes.md) | From the teacher's raw deck; slides: `m3-slides-he.pdf` (19 slides, 90 min; NotebookLM, patched) |
| 8 | 8.4 Functions with Parameters | 90 | 0 / 90 | Lab + Lab | [`L04-who-knows-this-variable-notes.md`](units/u8-functions-parameters/teacher/L04-who-knows-this-variable-notes.md) | Unit checkpoint; slides: `m4-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.1 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-event-listener-response-notes.md`](units/u9-event-driven-programming/teacher/L01-event-listener-response-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.2 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-click-the-turtle-notes.md`](units/u9-event-driven-programming/teacher/L02-click-the-turtle-notes.md) | From the teacher's raw deck; slides: `m2-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.3 Event-Driven Programming | 90 | 0 / 90 | Lab + Lab | [`L03-click-the-map-notes.md`](units/u9-event-driven-programming/teacher/L03-click-the-map-notes.md) | From the teacher's raw deck; slides: `m3-slides-he.pdf` (17 slides, 90 min; NotebookLM, patched) |
| 9 | 9.4 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L04-drive-with-the-arrows-notes.md`](units/u9-event-driven-programming/teacher/L04-drive-with-the-arrows-notes.md) | From the teacher's raw deck; slides: `m4-slides-he.pdf` (19 slides, 90 min; NotebookLM, patched) |
| 9 | 9.5 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L05-turtle-moves-by-itself-notes.md`](units/u9-event-driven-programming/teacher/L05-turtle-moves-by-itself-notes.md) | From the teacher's raw deck; slides: `m5-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.6 Event-Driven Programming | 90 | 0 / 90 | Lab + Lab | [`L06-final-checkpoint-notes.md`](units/u9-event-driven-programming/teacher/L06-final-checkpoint-notes.md) | Final checkpoint (the game); slides: `m6-slides-he.pdf` (15 slides, 90 min; NotebookLM, patched) |

## Unit tests

Unit tests are assessment time on top of the lesson minutes and are not counted in the time budget above. Each takes one 45-minute lesson slot, so schedule it deliberately (see **Deadline and pace**).

| Unit | Test | Forms | Files |
|---|---|---|---|
| 2 | Turtle & Graphics, 45 min, 25 multiple-choice questions | A and B | [`units/u2-turtle-graphics`](units/u2-turtle-graphics/README.md#unit-2-test) |
| 2 | Turtle basics (5 commands), 60 min, written: 2 MC + 2 analysis + 2 code | A | [`units/u2-turtle-graphics`](units/u2-turtle-graphics/README.md#unit-2-written-test) |
| 3 | **Q1** quiz Sun Nov 29 (10 min, inside the P1b lab) | — | [`units/u3-variables-io-arithmetic/assessment`](units/u3-variables-io-arithmetic/assessment) |
| 4 | **Q2** quiz Sun Jan 10, P5 (15 min) | built | [`units/u4-conditional-execution/assessment/q2-quiz-he.html`](units/u4-conditional-execution/assessment/q2-quiz-he.html) |
| 3–5 | **T1** test Sun Jan 17, P6 (45 min) | built | [`units/u5-loops/assessment/t1-test-he.html`](units/u5-loops/assessment/t1-test-he.html) |
| 7 | **Q3** quiz Sun Feb 7, P9 (15 min) | built | [`units/u7-algorithmic-problems/assessment/q3-quiz-he.html`](units/u7-algorithmic-problems/assessment/q3-quiz-he.html) |
| all | **T2** test Sun Feb 14, P10 (60 min, mock, incl. Turtle) | built | [`units/u5-loops/assessment/t2-test-he.html`](units/u5-loops/assessment/t2-test-he.html) |
| all | **R1** Sun Feb 28 P12, **R2** Sun Mar 7 P13 (45-min half-exam + review, mock, incl. Turtle) | built | [`units/u5-loops/assessment/r1-rehearsal-he.html`](units/u5-loops/assessment/r1-rehearsal-he.html), [`r2-rehearsal-he.html`](units/u5-loops/assessment/r2-rehearsal-he.html) |

## Keeping this up to date

When a meeting is added or its timing changes:
1. Add or update its row in the **Meeting log**, and mark it 🔶 in the **Schedule** (✅ only after the teacher approves it).
2. Update that unit's **Planned minutes**, **Remaining** and **Built** in the time budget, and the totals.
3. A unit's planned minutes must not exceed its official minutes. If they would, cut the lesson or
   note the overrun in the unit row with the reason.
4. Update the status of the topics it covers in the unit's `unit-strategy.md` ("Official topics and hours"),
   and remove any gap it closes from **Open coverage gaps**.
5. Layout: the student lesson page is `units/<unit>/lessons/L<NN>-<slug>.md` (Hebrew lab brief) with its generated `.html` deck
   (`python tools/lesson-decks/build_decks.py`); the teacher plan is `teacher/L<NN>-<slug>-notes.md`; the NotebookLM PDF is
   `lessons/L<NN>-<slug>/slides-he.pdf`. Inserting a lesson means renumbering with `git mv`.
6. Update the unit's entry page `README.md`, its `unit-plan.md` and the root `CONTENTS.md`, then run the checks in `units/README.md`.

After each lesson is taught:
1. Fill in **Taught on** in the **Schedule**.
2. Recheck **Deadline and pace**: meetings left in the schedule must not exceed meetings left before the exam.

Each unit folder's `unit-strategy.md` has the full official scope,
per-meeting breakdown, exit criteria, depth boundary and enrichment notes
for that unit.
