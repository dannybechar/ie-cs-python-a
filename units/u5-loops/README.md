# Unit 5 — Repetition and Loops

Python A, Grade 7 · 8 academic hours = 4 meetings = 360 minutes (90 theory / 270 practice). 4 lessons: the Hebrew lab brief is the lesson page, the Hebrew slide deck is a PDF beside it. Official scope: [`unit-strategy.md`](unit-strategy.md).

[Back to the ordered table of contents](../../CONTENTS.md) · [Repository home](../../README.md)

## Start here

| I want to… | Open |
|---|---|
| Read the unit's official scope, topics and hours | [`unit-strategy.md`](unit-strategy.md) |
| Read the background paper | *not yet added* (see below) |
| See the lesson sequence, minutes and status | [`unit-plan.md`](unit-plan.md) |
| Open a lesson (Hebrew lab brief + slide deck) | [Lessons in teaching order](#lessons-in-teaching-order) |
| Get the student starter code and the extra-practice pack | [`exercises/`](exercises) |
| Plan a lesson, see solutions, answer keys, run of show (**teacher-only, do not distribute**) | [`teacher/`](teacher) |
| See external reviews | [`docs/reviews/`](../../docs/reviews/README.md) (no per-unit `feedback/` folder) |

## Background paper: go straight to a statement

The unit's background paper (`background-paper.md`) is **not yet added**; it is to be supplied by the owner and copied in unchanged. Until then the official scope per topic is in [`unit-strategy.md`](unit-strategy.md) and the ministry traceability is in [`docs/ministry-program/`](../../docs/ministry-program/README.md). There are no anchors to link, so the statement table is omitted.

## Lessons in teaching order

| # | Lesson (Hebrew lab brief as `.md`; HTML deck; slide PDF) | Level (theory / practice min) | Review status |
|---|---|---|---|
| 1 | **Unit 5.1 — Repetition and Loops** · Why Loops — `for`, `range` and `range` with a step<br>[md](lessons/L01-for-loops.md) · [html](lessons/L01-for-loops.html) · [slides PDF](lessons/L01-for-loops/slides-he.pdf) · [slide deck draft](lessons/L01-for-loops/slides-draft-he.html) | 45 / 45 (+ step extension) | Approved v1 plan; retimed 2026-12-30 to fold in 5.2's step basics + close with the Q2 quiz (exam-first re-plan) — not yet re-reviewed |
| 2 | **Unit 5.2 — Repetition and Loops** · `range(start, stop, step)` and Turtle<br>[md](lessons/L02-range-with-step.md) · [html](lessons/L02-range-with-step.html) · [slides PDF](lessons/L02-range-with-step/slides-he.pdf) · [slide deck draft](lessons/L02-range-with-step/slides-draft-he.html) | 0 / 90 | Approved v1 plan, but **not taught as its own meeting before the exam** (2026-12-30) — only its step basics, folded into 5.1; the rest (Turtle, Boom-7, `sequences()`) waits for post-exam time |
| 3 | **Unit 5.3 — Repetition and Loops** · Until the Job Is Done — the `while` Loop<br>[md](lessons/L03-until-the-job-is-done.md) · [html](lessons/L03-until-the-job-is-done.html) · [slides PDF](lessons/L03-until-the-job-is-done/slides-he.pdf) · [slide deck draft](lessons/L03-until-the-job-is-done/slides-draft-he.html) | 45 / 45 | Approved by the teacher |
| 4 | **Unit 5.4 — Repetition and Loops** · Loops Inside Loops — Nesting, Rolling Execution and the Unit Checkpoint<br>[md](lessons/L04-loops-inside-loops.md) · [html](lessons/L04-loops-inside-loops.html) · [slides PDF](lessons/L04-loops-inside-loops/slides-he.pdf) · [slide deck draft](lessons/L04-loops-inside-loops/slides-draft-he.html) | 0 / 90 | Approved by the teacher |

The `.html` decks are generated from the `.md` lesson pages by [`tools/lesson-decks/`](../../tools/lesson-decks/README.md); they have not been reviewed by the teacher. GitHub shows `.html` as source: open a downloaded copy in a browser.

## Teacher-only material (do not distribute)

| File | What it is |
|---|---|
| [`teacher/L01-for-loops-notes.md`](teacher/L01-for-loops-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L02-range-with-step-notes.md`](teacher/L02-range-with-step-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L03-until-the-job-is-done-notes.md`](teacher/L03-until-the-job-is-done-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L04-loops-inside-loops-notes.md`](teacher/L04-loops-inside-loops-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L03-until-the-job-is-done-lab-key-he.md`](teacher/L03-until-the-job-is-done-lab-key-he.md) · [`teacher/L03-until-the-job-is-done-homework-key-he.md`](teacher/L03-until-the-job-is-done-homework-key-he.md) | Answer keys for the 5.3 lab/homework worksheets, added 2026-12-30 (post-exam build, taught 21 Mar 2027) |
| [`teacher/L04-loops-inside-loops-lab-key-he.md`](teacher/L04-loops-inside-loops-lab-key-he.md) · [`teacher/L04-loops-inside-loops-homework-key-he.md`](teacher/L04-loops-inside-loops-homework-key-he.md) | Answer keys for the 5.4 lab/homework worksheets, added 2026-12-30 (post-exam build, taught 28 Mar 2027) |
| [`teacher/p6-mixed-lab-notes.md`](teacher/p6-mixed-lab-notes.md) | P6's 45-min ungraded review lab (Units 3–5), added 2026-12-30 |
| [`teacher/t1-test-key-he.md`](teacher/t1-test-key-he.md) | Answer key and scoring for the T1 test, added 2026-12-30 |
| [`teacher/p10-mixed-lab-notes.md`](teacher/p10-mixed-lab-notes.md) | P10's 30-min ungraded review lab (Unit 7 + functions), added 2026-12-30 |
| [`teacher/t2-test-key-he.md`](teacher/t2-test-key-he.md) | Answer key and scoring for the T2 test, added 2026-12-30 |
| [`teacher/p11-t2-feedback-gap-closing-notes.md`](teacher/p11-t2-feedback-gap-closing-notes.md) | P11's structure, added 2026-12-30 — **stub**, fill in after T2 is graded |
| [`teacher/r1-rehearsal-key-he.md`](teacher/r1-rehearsal-key-he.md) | Answer key, scoring and review plan for R1, added 2026-12-30 |
| [`teacher/r2-rehearsal-key-he.md`](teacher/r2-rehearsal-key-he.md) | Answer key, scoring, review and logistics plan for R2, added 2026-12-30 |
| [`teacher/solutions/`](teacher/solutions) | 4 reference solutions (`*_Reference.py` and extras) |

## Status and open checks

- 4 of 4 lessons approved by the teacher (the addendum, where present, is outside the official meetings).
- Background paper: not yet added. The anchor-link check cannot run for this unit until it exists.
- HTML decks: generated from the lab briefs, checked in a browser for layout and printing on one sample deck only; not reviewed by the teacher.
- Ministry alignment: see [`docs/ministry-program/`](../../docs/ministry-program/README.md) and [`deck-sheet-backlog.md`](../../docs/ministry-program/deck-sheet-backlog.md) for open deck and sheet items.

## Detailed materials index

8 academic hours = 4 meetings = 360 minutes (90 theory / 270 practice).

## Meetings and materials

| Meeting | Type | File | What it is |
|---|---|---|---|
| **Unit** | Strategy | [`unit-strategy.md`](unit-strategy.md) | Official scope, topics, hours and the meeting breakdown |
| **5.1** Why Loops (+ 5.2's step basics, 2026-12-30) | Lesson | [`teacher/L01-for-loops-notes.md`](teacher/L01-for-loops-notes.md) | Lesson plan (includes `+=` as recognition, a Turtle-free `range`-with-a-step extension, and closes with the Q2 quiz — see the correction note at the top) |
|  | Exercise | [`lessons/L01-for-loops.md`](lessons/L01-for-loops.md) | Hebrew lab brief (function-wrapper wording dropped, per the Unit 4 precedent) |
|  | Exercise | [`Loops_Starter.py`](exercises/Loops_Starter.py) | Warm-up: `print` outside the loop |
|  | Exercise | [`Loops_Reference.py`](teacher/solutions/Loops_Reference.py) | Solutions, one function per task, plus the `+=` form and `countdown()` (the folded-in step task) |
|  | Lesson | [`lessons/L01-for-loops/slides-he.pdf`](lessons/L01-for-loops/slides-he.pdf) | Hebrew slide deck (20 slides, NotebookLM, patched) — **pre-alignment**, doesn't show the step extension yet |
|  | Lesson | [`lessons/L01-for-loops/slides-draft-he.html`](lessons/L01-for-loops/slides-draft-he.html) | Draft presentation-style slide deck (17 slides, animated, no invented theme, includes the folded-in step/running-total content); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L01-for-loops-lab-he.docx`](assessment/L01-for-loops-lab-he.docx) (5 questions) · [`assessment/L01-for-loops-homework-he.docx`](assessment/L01-for-loops-homework-he.docx) (3 questions) | Plain-text worksheets, `for`/`range(n)`/`+=` only (no `while`/nested loops/random); not yet teacher-reviewed; keys: [`teacher/L01-for-loops-lab-key-he.md`](teacher/L01-for-loops-lab-key-he.md) · [`teacher/L01-for-loops-homework-key-he.md`](teacher/L01-for-loops-homework-key-he.md) |
|  | Assessment | [`../u4-conditional-execution/assessment/q2-quiz-he.html`](../u4-conditional-execution/assessment/q2-quiz-he.html) | **Q2 quiz** (Unit 4 content — filed under Unit 4's assessment folder, administered at the close of this meeting); key: [`../u4-conditional-execution/teacher/q2-quiz-key-he.md`](../u4-conditional-execution/teacher/q2-quiz-key-he.md) |
| **5.2** `range` with a Step — **not taught as its own meeting before the exam** (2026-12-30); only its step basics, above | Lesson | [`teacher/L02-range-with-step-notes.md`](teacher/L02-range-with-step-notes.md) | Lesson plan (includes the `end` block and `for` + `if %`) — kept for post-exam use |
|  | Exercise | [`lessons/L02-range-with-step.md`](lessons/L02-range-with-step.md) | Hebrew lab brief |
|  | Exercise | [`Ranges_Starter.py`](exercises/Ranges_Starter.py) | Task 1: a `range` boundary bug |
|  | Exercise | [`Ranges_Reference.py`](teacher/solutions/Ranges_Reference.py) | Solutions, one function per task, plus `end`, multiples, 7-boom, one-line countdown |
|  | Lesson | [`lessons/L02-range-with-step/slides-he.pdf`](lessons/L02-range-with-step/slides-he.pdf) | Hebrew slide deck (17 slides, NotebookLM, patched) |
|  | Lesson | [`lessons/L02-range-with-step/slides-draft-he.html`](lessons/L02-range-with-step/slides-draft-he.html) | Draft presentation-style slide deck (17 slides, animated, no invented theme, built from the lesson's full content even though only part is pre-exam-taught); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L02-range-with-step-lab-he.docx`](assessment/L02-range-with-step-lab-he.docx) (5 questions) · [`assessment/L02-range-with-step-homework-he.docx`](assessment/L02-range-with-step-homework-he.docx) (3 questions) | Plain-text worksheets, `range(start, stop, step)` incl. negative step, `end=` (no Turtle); not yet teacher-reviewed; keys: [`teacher/L02-range-with-step-lab-key-he.md`](teacher/L02-range-with-step-lab-key-he.md) · [`teacher/L02-range-with-step-homework-key-he.md`](teacher/L02-range-with-step-homework-key-he.md) |
| **5.3** (Sun 21 Mar 2027) Until the Job Is Done | Lesson | [`teacher/L03-until-the-job-is-done-notes.md`](teacher/L03-until-the-job-is-done-notes.md) | Lesson plan (includes the finite/endless drill and `digit_sum()`); post-exam date confirmed 2026-12-30 |
|  | Exercise | [`lessons/L03-until-the-job-is-done.md`](lessons/L03-until-the-job-is-done.md) | Hebrew lab brief |
|  | Exercise | [`While_Starter.py`](exercises/While_Starter.py) | Warm-up: a loop with no update |
|  | Exercise | [`While_Reference.py`](teacher/solutions/While_Reference.py) | Solutions, one function per task, plus `digit_sum()` |
|  | Lesson | [`lessons/L03-until-the-job-is-done/slides-he.pdf`](lessons/L03-until-the-job-is-done/slides-he.pdf) | Hebrew slide deck (20 slides, NotebookLM, patched) |
|  | Lesson | [`lessons/L03-until-the-job-is-done/slides-draft-he.html`](lessons/L03-until-the-job-is-done/slides-draft-he.html) | Draft presentation-style slide deck (animated, no invented theme); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L03-until-the-job-is-done-lab-he.docx`](assessment/L03-until-the-job-is-done-lab-he.docx) (5 questions) · [`assessment/L03-until-the-job-is-done-homework-he.docx`](assessment/L03-until-the-job-is-done-homework-he.docx) (3 questions) | Plain-text worksheets; not yet teacher-reviewed; keys: [`teacher/L03-until-the-job-is-done-lab-key-he.md`](teacher/L03-until-the-job-is-done-lab-key-he.md) · [`teacher/L03-until-the-job-is-done-homework-key-he.md`](teacher/L03-until-the-job-is-done-homework-key-he.md) |
| **5.4** (Sun 28 Mar 2027) Loops Inside Loops | Lesson | [`teacher/L04-loops-inside-loops-notes.md`](teacher/L04-loops-inside-loops-notes.md) | Lesson plan, including the checkpoint and the exam-prep homework list; post-exam date confirmed 2026-12-30 |
|  | Exercise | [`lessons/L04-loops-inside-loops.md`](lessons/L04-loops-inside-loops.md) | Hebrew lab brief |
|  | Exercise | [`Nested_Starter.py`](exercises/Nested_Starter.py) | Task 1: `print()` in the wrong loop |
|  | Exercise | [`Nested_Reference.py`](teacher/solutions/Nested_Reference.py) | Solutions, one function per task, plus `super_python()`; the flower is optional |
|  | Lesson | [`lessons/L04-loops-inside-loops/slides-he.pdf`](lessons/L04-loops-inside-loops/slides-he.pdf) | Hebrew slide deck (18 slides, NotebookLM, patched) |
|  | Lesson | [`lessons/L04-loops-inside-loops/slides-draft-he.html`](lessons/L04-loops-inside-loops/slides-draft-he.html) | Draft presentation-style slide deck (animated, no invented theme); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L04-loops-inside-loops-lab-he.docx`](assessment/L04-loops-inside-loops-lab-he.docx) (5 questions) · [`assessment/L04-loops-inside-loops-homework-he.docx`](assessment/L04-loops-inside-loops-homework-he.docx) (3 questions) | Plain-text worksheets, Unit 5 checkpoint integration; not yet teacher-reviewed; keys: [`teacher/L04-loops-inside-loops-lab-key-he.md`](teacher/L04-loops-inside-loops-lab-key-he.md) · [`teacher/L04-loops-inside-loops-homework-key-he.md`](teacher/L04-loops-inside-loops-homework-key-he.md) |
| **Unit** | Exercise | [`Extra_Practice_Unit5.md`](exercises/Extra_Practice_Unit5.md) | Take-home extra practice pack (zero class minutes): ministry-based exercises with source references, no solutions |
| **P6** (17 Jan 2027) Mixed review + **T1 test** | Lesson | [`teacher/p6-mixed-lab-notes.md`](teacher/p6-mixed-lab-notes.md) | 45-minute ungraded review lab across Units 3–5, stations reused from already-approved tasks (not new content) |
|  | Assessment | [`assessment/t1-test-he.html`](assessment/t1-test-he.html) (10 questions, 40 points) | **T1 test**, 45 min, no computer, Units 3–5 (same boxed/bordered style as Unit 3's Q1 and Unit 4's Q2); key: [`teacher/t1-test-key-he.md`](teacher/t1-test-key-he.md) |
| **P10** (14 Feb 2027) Mixed review + **T2 test** | Lesson | [`teacher/p10-mixed-lab-notes.md`](teacher/p10-mixed-lab-notes.md) | 30-minute ungraded review lab, 3 stations (Unit 7, functions, Turtle combined — added 2026-12-30 once Turtle was confirmed examined), stations reused from already-approved tasks |
|  | Assessment | [`assessment/t2-test-he.html`](assessment/t2-test-he.html) (12 questions, 66 points) | **T2 test**, 60 min, no computer, all examined chapters (3, 4, 5, 7, Turtle, functions), mafmar-style format; key: [`teacher/t2-test-key-he.md`](teacher/t2-test-key-he.md) |
| **P11** (21 Feb 2027) T2 feedback + gap closing | Lesson | [`teacher/p11-t2-feedback-gap-closing-notes.md`](teacher/p11-t2-feedback-gap-closing-notes.md) | **Stub**, added 2026-12-30 — structure only; weak-topic content depends on T2 results, filled in after grading, **except** its Turtle-combined station (§3a), which is fixed regardless of T2. The former flex slot, reused a second time |
| **P12** (28 Feb 2027) R1 rehearsal | Assessment | [`assessment/r1-rehearsal-he.html`](assessment/r1-rehearsal-he.html) (10 questions, 51 points) | **R1**, 45-min half-exam in mafmar-style format (mock — no usable past exam found), including a Turtle+condition question, followed by immediate review in the same meeting; key + review plan: [`teacher/r1-rehearsal-key-he.md`](teacher/r1-rehearsal-key-he.md) |
| **P13** (7 Mar 2027) R2 rehearsal | Assessment | [`assessment/r2-rehearsal-he.html`](assessment/r2-rehearsal-he.html) (10 questions, 53 points) | **R2**, 45-min half-exam (no new material), including a Turtle+function question, followed by its own review only (the aids sheet and exam logistics moved to 14 Mar below, decided 2026-12-30); key + review plan: [`teacher/r2-rehearsal-key-he.md`](teacher/r2-rehearsal-key-he.md) |
| **14 Mar 2027** Final review & logistics | Assessment | [`assessment/exam-aids-sheet-he.html`](assessment/exam-aids-sheet-he.html) | Exam aids sheet (דף עזר), syntax reference only, built 2026-12-30 — scoped to the taught pre-exam material (incl. Turtle and `not`), nothing post-exam (no `while`, strings, random, parameters/global, events). Exam-day logistics and quick-fire per-chapter Q&A content are **not yet written** |
