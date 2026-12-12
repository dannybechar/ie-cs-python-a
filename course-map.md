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
- **Approved plan:** [`docs/plan-to-mafmar-2027-03-15.md`](docs/plan-to-mafmar-2027-03-15.md): 16 Sundays from 22 Nov to 14 Mar (6 Dec skipped), 10 of them for exam material (3.2 on Nov 22 included), then tests, gap closing and two full rehearsals.
- **Exam scope:** chapters 1–5 and 7, without `not`, `while`, nested loops, strings, random numbers, `global`, parameters, event-driven programming, or Turtle combined with variables, conditions, loops or algorithms. Exam-first order is now the **Schedule** below: before 15 Mar only 3.2, 4.1–4.4, 5.1–5.2, 7.1–7.2 and exam-scope functions (8.2 trimmed) are taught; meetings 5.3, 5.4, 6.1–6.4, 7.3, 8.1, 8.3, 8.4 and 9.1–9.6 come after the exam.
- **After the exam:** 16 meetings remain for about 11–14 Sundays (from 21 Mar, minus the Passover break and holidays); merging will be needed, to be decided later.
- **Check after every lesson:** the plan's meeting for that Sunday was taught. There is no flex slot left (it absorbed the move of 3.2 to Nov 22).

## Open coverage gaps

Official topics that no planned meeting fully covers yet. Details are in each unit's `unit-strategy.md`, under "Official topics and hours".

| Unit | Gap | Fix to plan |
|---|---|---|
| — | None: every official topic is covered by a built meeting (rolling condition `elif` was added to 4.4 on 2026-11-13; the earlier claim that it was not official was wrong, see python-a.pdf p.4) | — |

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

### Before the exam: P1–P16 (Sundays, 6 Dec skipped)

| Plan | Sunday | Content (exam scope only) | Quiz / test | Built | Status |
|---|---|---|---|:---:|:---:|
| P1 | Nov 22 | 3.2 Input/Output & Arithmetic (first teaching of `input()`, operations, 30-min lab), then **Q1 quiz** (10 min, variables) as an exit ticket | **Q1** quiz, Unit 3 | ✅ / ✅ Q1 | ▶ |
| P2 | Nov 29 | 4.1 + 4.2 Boolean expressions, truth tables, `and`/`or`/`not` (one meeting, split into two lesson pages) | | ✂ | ⏳ |
| P3 | Dec 13 | 4.3 `if`, `if/else`, input filter | | ✂ | ⏳ |
| P4 | Dec 20 | 4.4 compound conditions, nesting, `elif` (no Turtle part, no `not`) | | ✂ | ⏳ |
| P5 | Dec 27 | 5.1 `for` and `range`, loop variable, running total | **Q2** quiz, Unit 4 (15 min) | ✂ / ❌ Q2 | ⏳ |
| P6 | Jan 3 | 5.2 `range` with a step; loops with a total (Turtle only as an optional extra) | | ✂ | ⏳ |
| P7 | Jan 10 | Mixed lab: chapters 3, 4, 5 | **T1** test, Units 3–5 (45 min) | ❌ | ⏳ |
| P8 | Jan 17 | T1 feedback (15 min) + 7.1 counter pattern | | ✂ | ⏳ |
| P9 | Jan 24 | 7.2 accumulator, average, minimum and maximum | | ✂ | ⏳ |
| P10 | Jan 31 | Functions in exam scope: structure, call, no parameters, no return, naming and documentation (8.2 trimmed) | **Q3** quiz, Unit 7 (15 min) | ✂ / ❌ Q3 | ⏳ |
| P11 | Feb 7 | Mixed lab across all examined chapters | **T2** test, all chapters (60 min) | ❌ | ⏳ |
| P12 | Feb 14 | T2 feedback and gap closing by weak topic, Turtle basics refresher (**the former flex slot, now used**) | Retake quizzes by topic | ❌ | ⏳ |
| P13 | Feb 21 | Rehearsal | **R1** past exam, exam conditions | ❌ | ⏳ |
| P14 | Feb 28 | Review of R1, targeted practice, exam technique | | ❌ | ⏳ |
| P15 | Mar 7 | Rehearsal | **R2** second exam, exam conditions | ❌ | ⏳ |
| P16 | Mar 14 | Review of R2, aids sheet, logistics, quick-fire questions; **no new material** | | ❌ | ⏳ |
| — | **Mon Mar 15** | **Mafmar exam** | | | |

No flex slot is left: if a Sunday is lost, shorten the T1 feedback and the P14 practice, and fold exam technique into P16.

### After the exam: not examined on 15 Mar

16 meetings, but only **12 Sundays** are expected (Mar 21, 28, Apr 4; Passover break Apr 11–25; then May 2 to Jun 27, with the end of the school year still to confirm). Four meetings will need merging or an extra slot: decide after the exam.

| Order | Meeting | Content | Built | Status |
|---:|---|---|:---:|:---:|
| 1 | 5.3 Repetition and Loops | `while`, update, sentinel, `for` vs `while` | ✅ | ⏳ |
| 2 | 5.4 Repetition and Loops | Nested loops, rolling execution, checkpoint | ✅ | ⏳ |
| 3 | 6.1 Strings | `str`, empty string, `len`, indexes | ✅ | ⏳ |
| 4 | 6.2 Strings | `+` and `*`, `in`, loop over characters | ✅ | ⏳ |
| 5 | 6.3 Strings | Slicing | ✅ | ⏳ |
| 6 | 6.4 Strings | String operations, Turtle `write`, checkpoint | ✅ | ⏳ |
| 7 | 7.3 Algorithmic Problems | Random numbers, simulation, Turtle random walk | ✅ | ⏳ |
| 8 | 8.1 Functions with Parameters | Why functions; definition vs call; `main()` | ✅ | ⏳ |
| 9 | 8.3 Functions with Parameters | Parameters and arguments; Turtle sizes | ✅ | ⏳ |
| 10 | 8.4 Functions with Parameters | Scope, `global`, Turtle spiral, checkpoint | ✅ | ⏳ |
| 11–16 | 9.1–9.6 Event-Driven Programming | Events, `onclick`, `onscreenclick`, keyboard, timer, final game | ✅ | ⏳ |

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
| 3 | 3.1 Variables, Input/Output & Arithmetic | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-the-rovers-memory-notes.md`](units/u3-variables-io-arithmetic/teacher/L01-the-rovers-memory-notes.md) | New; closes the Turtle-variables and compound-output gaps; slides: `m1-slides-he.pdf` (22 slides) |
| 3 | 3.2 Variables, Input/Output & Arithmetic | 90 | 0 / 90 | Lab + Lab | [`L02-from-input-to-result-notes.md`](units/u3-variables-io-arithmetic/teacher/L02-from-input-to-result-notes.md) | Slides: `m2-slides-he.pdf` (22 slides, 90 min; skip 2-3 and 12-13) + `m2-addon-slides-he.pdf` (8 slides); 3-min recap, 8 min first teaching of `input()`, 30-min lab (lab sheet tasks 1 and 3; swap carried to 4.1), Q1 quiz as exit ticket; run of show in `m2-run-of-show-he.md` |
| 4 | 4.1 + 4.2 Conditional Execution (one meeting; comparisons + connectives) | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-comparisons-notes.md`](units/u4-conditional-execution/teacher/L01-comparisons-notes.md) | Inspired by the teacher's raw deck; slides: `m1-slides-he.pdf` (23 slides, 90 min; NotebookLM, patched) |
| 4 | 4.3 Conditional Execution | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-the-rover-decides-notes.md`](units/u4-conditional-execution/teacher/L03-the-rover-decides-notes.md) | Inspired by the teacher's raw deck; slides: `m2-slides-he.pdf` (25 slides, 90 min; NotebookLM, patched) |
| 4 | 4.4 Conditional Execution | 90 | 0 / 90 | Lab + Lab | [`L04-the-rover-at-the-junction-notes.md`](units/u4-conditional-execution/teacher/L04-the-rover-at-the-junction-notes.md) | Unit checkpoint (practical + tracing); slides: `m3-slides-he.pdf` (16 slides, 90 min; NotebookLM, patched) |
| 5 | 5.1 Repetition and Loops | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-the-rover-repeats-notes.md`](units/u5-loops/teacher/L01-the-rover-repeats-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 5 | 5.2 Repetition and Loops | 90 | 0 / 90 | Lab + Lab | [`L02-the-rover-draws-in-steps-notes.md`](units/u5-loops/teacher/L02-the-rover-draws-in-steps-notes.md) | From the teacher's raw deck; slides: `m2-slides-he.pdf` (17 slides, 90 min; NotebookLM, patched) |
| 5 | 5.3 Repetition and Loops | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L03-until-the-job-is-done-notes.md`](units/u5-loops/teacher/L03-until-the-job-is-done-notes.md) | From the teacher's raw deck; slides: `m3-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
| 5 | 5.4 Repetition and Loops | 90 | 0 / 90 | Lab + Lab | [`L04-loops-inside-loops-notes.md`](units/u5-loops/teacher/L04-loops-inside-loops-notes.md) | Unit checkpoint (practical + theory); slides: `m4-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 6 | 6.1 Strings | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-the-rovers-message-notes.md`](units/u6-strings/teacher/L01-the-rovers-message-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (20 slides, 90 min; NotebookLM, patched) |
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
| 9 | 9.1 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L01-the-rover-waits-for-orders-notes.md`](units/u9-event-driven-programming/teacher/L01-the-rover-waits-for-orders-notes.md) | From the teacher's raw deck; slides: `m1-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.2 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L02-click-the-rover-notes.md`](units/u9-event-driven-programming/teacher/L02-click-the-rover-notes.md) | From the teacher's raw deck; slides: `m2-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.3 Event-Driven Programming | 90 | 0 / 90 | Lab + Lab | [`L03-click-the-map-notes.md`](units/u9-event-driven-programming/teacher/L03-click-the-map-notes.md) | From the teacher's raw deck; slides: `m3-slides-he.pdf` (17 slides, 90 min; NotebookLM, patched) |
| 9 | 9.4 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L04-drive-with-the-arrows-notes.md`](units/u9-event-driven-programming/teacher/L04-drive-with-the-arrows-notes.md) | From the teacher's raw deck; slides: `m4-slides-he.pdf` (19 slides, 90 min; NotebookLM, patched) |
| 9 | 9.5 Event-Driven Programming | 90 | 45 / 45 | 45 knowledge + 45 lab | [`L05-the-rover-moves-by-itself-notes.md`](units/u9-event-driven-programming/teacher/L05-the-rover-moves-by-itself-notes.md) | From the teacher's raw deck; slides: `m5-slides-he.pdf` (18 slides, 90 min; NotebookLM, patched) |
| 9 | 9.6 Event-Driven Programming | 90 | 0 / 90 | Lab + Lab | [`L06-mission-game-notes.md`](units/u9-event-driven-programming/teacher/L06-mission-game-notes.md) | Final checkpoint (the game); slides: `m6-slides-he.pdf` (15 slides, 90 min; NotebookLM, patched) |

## Unit tests

Unit tests are assessment time on top of the lesson minutes and are not counted in the time budget above. Each takes one 45-minute lesson slot, so schedule it deliberately (see **Deadline and pace**).

| Unit | Test | Forms | Files |
|---|---|---|---|
| 2 | Turtle & Graphics, 45 min, 25 multiple-choice questions | A and B | [`units/u2-turtle-graphics`](units/u2-turtle-graphics/README.md#unit-2-test) |
| 2 | Turtle basics (5 commands), 60 min, written: 2 MC + 2 analysis + 2 code | A | [`units/u2-turtle-graphics`](units/u2-turtle-graphics/README.md#unit-2-written-test) |
| 3 | **Q1** quiz Sun Nov 22 (10 min) and practice mock test | — | [`units/u3-variables-io-arithmetic/assessment`](units/u3-variables-io-arithmetic/assessment) |
| 4 | **Q2** quiz Sun Dec 27 (15 min) | not built | — |
| 3–5 | **T1** test Sun Jan 10 (45 min) | not built | — |
| 7 | **Q3** quiz Sun Jan 31 (15 min) | not built | — |
| all | **T2** test Sun Feb 7 (60 min) | not built | — |
| all | **R1** Sun Feb 21, **R2** Sun Mar 7 (past exams, exam conditions) | not built | — |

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
