# Unit 7 — Algorithmic Problems

Python A, Grade 7 · 6 academic hours = 3 meetings = 270 minutes (45 theory / 225 practice). 3 lessons: the Hebrew lab brief is the lesson page, the Hebrew slide deck is a PDF beside it. Official scope: [`unit-strategy.md`](unit-strategy.md).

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
| 1 | **Unit 7.1 — Algorithmic Problems** · How Many Times? — the Counter Pattern<br>[md](lessons/L01-how-many-times.md) · [html](lessons/L01-how-many-times.html) · [slides PDF](lessons/L01-how-many-times/slides-he.pdf) · [slide deck draft](lessons/L01-how-many-times/slides-draft-he.html) | 0 / 75 (+ 15 min T1 feedback) | Approved v1 plan; retimed 2026-12-30 for P7 (shares its 90 min with T1 feedback; Task 3 dropped as a Unit 6 forward reference) — not yet re-reviewed |
| 2 | **Unit 7.2 — Algorithmic Problems** · Sum, Average and Extremes — Accumulator, Minimum and Maximum<br>[md](lessons/L02-sum-average-and-extremes.md) · [html](lessons/L02-sum-average-and-extremes.html) · [slides PDF](lessons/L02-sum-average-and-extremes/slides-he.pdf) · [slide deck draft](lessons/L02-sum-average-and-extremes/slides-draft-he.html) | 0 / 90 | Approved v1 plan; retimed 2026-12-30 for P8 (donations task rebuilt without `while`, a Unit 5.3 dependency) — not yet re-reviewed |
| 3 | **Unit 7.3 — Algorithmic Problems** · Roll the Dice — Random Numbers, Simulations and the Unit Checkpoint<br>[md](lessons/L03-roll-the-dice.md) · [html](lessons/L03-roll-the-dice.html) · [slides PDF](lessons/L03-roll-the-dice/slides-he.pdf) · [slide deck draft](lessons/L03-roll-the-dice/slides-draft-he.html) | 45 / 45 | Approved by the teacher |

The `.html` decks are generated from the `.md` lesson pages by [`tools/lesson-decks/`](../../tools/lesson-decks/README.md); they have not been reviewed by the teacher. GitHub shows `.html` as source: open a downloaded copy in a browser.

## Teacher-only material (do not distribute)

| File | What it is |
|---|---|
| [`teacher/L01-how-many-times-notes.md`](teacher/L01-how-many-times-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L02-sum-average-and-extremes-notes.md`](teacher/L02-sum-average-and-extremes-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L03-roll-the-dice-notes.md`](teacher/L03-roll-the-dice-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L03-roll-the-dice-lab-key-he.md`](teacher/L03-roll-the-dice-lab-key-he.md) · [`teacher/L03-roll-the-dice-homework-key-he.md`](teacher/L03-roll-the-dice-homework-key-he.md) | Answer keys for the 7.3 lab/homework worksheets, added 2026-12-30 (post-exam build, taught 9 May 2027) |
| [`teacher/L01-how-many-times-lab-key-he.md`](teacher/L01-how-many-times-lab-key-he.md) | Answer key and scoring for the 7.1 lab worksheet, added 2026-12-30 |
| [`teacher/q3-quiz-key-he.md`](teacher/q3-quiz-key-he.md) | Answer key and scoring for the Q3 quiz, added 2026-12-30 |
| [`teacher/solutions/`](teacher/solutions) | 3 reference solutions (`*_Reference.py` and extras) |

## Status and open checks

- 3 of 3 lessons approved by the teacher (the addendum, where present, is outside the official meetings).
- Background paper: not yet added. The anchor-link check cannot run for this unit until it exists.
- HTML decks: generated from the lab briefs, checked in a browser for layout and printing on one sample deck only; not reviewed by the teacher.
- Ministry alignment: see [`docs/ministry-program/`](../../docs/ministry-program/README.md) and [`deck-sheet-backlog.md`](../../docs/ministry-program/deck-sheet-backlog.md) for open deck and sheet items.

## Detailed materials index

6 academic hours = 3 meetings = 270 minutes (45 theory / 225 practice).

## Meetings and materials

| Meeting | Type | File | What it is |
|---|---|---|---|
| **Unit** | Strategy | [`unit-strategy.md`](unit-strategy.md) | Official scope, topics, hours and the meeting breakdown |
| **P7** (24 Jan 2027) T1 feedback + 7.1 How Many Times? | Lesson | [`teacher/L01-how-many-times-notes.md`](teacher/L01-how-many-times-notes.md) | Lesson plan — see the 2026-12-30 correction note: 15 min T1 feedback first, Task 3 dropped (Unit 6 forward reference), warm-up is now a teacher demo + write-it-yourself |
|  | Exercise | [`lessons/L01-how-many-times.md`](lessons/L01-how-many-times.md) | Hebrew lab brief (function-wrapper wording dropped; `## דף עזר` moved to the end) |
|  | Exercise | [`Counters_Starter.py`](exercises/Counters_Starter.py) | Warm-up: a counter with two bugs (now a teacher demo, not a student task) |
|  | Exercise | [`Counters_Reference.py`](teacher/solutions/Counters_Reference.py) | Solutions, one function per task: warm-up, coin counter with `elif`, `+=` shorthand, `passed_count` (55), three-counter `survey`, `count_digits` (take-home, parked for post-exam Unit 6) |
|  | Lesson | [`lessons/L01-how-many-times/slides-he.pdf`](lessons/L01-how-many-times/slides-he.pdf) | Hebrew slide deck (17 slides, NotebookLM, patched) — **pre-alignment**, still shows the dropped Task 3 |
|  | Lesson | [`lessons/L01-how-many-times/slides-draft-he.html`](lessons/L01-how-many-times/slides-draft-he.html) | Draft presentation-style slide deck (14 slides, animated, no invented theme, Task 3 correctly omitted); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L01-how-many-times-lab-he.docx`](assessment/L01-how-many-times-lab-he.docx) (five questions, **rebuilt 2026-12-30 from four**) | Same plain layout/format as the Unit 3/4 labs; not yet re-reviewed since the rebuild; key: [`teacher/L01-how-many-times-lab-key-he.md`](teacher/L01-how-many-times-lab-key-he.md) |
|  | Assessment | [`assessment/L01-how-many-times-homework-he.docx`](assessment/L01-how-many-times-homework-he.docx) (three questions) | New 2026-12-30, take-home; not yet teacher-reviewed; key: [`teacher/L01-how-many-times-homework-key-he.md`](teacher/L01-how-many-times-homework-key-he.md) |
| **P8** (31 Jan 2027) 7.2 Sum, Average and Extremes | Lesson | [`teacher/L02-sum-average-and-extremes-notes.md`](teacher/L02-sum-average-and-extremes-notes.md) | Lesson plan — see the 2026-12-30 correction note: donations task rebuilt as a `for`-loop filter (no `while`, a Unit 5.3 dependency not taught yet) |
|  | Exercise | [`lessons/L02-sum-average-and-extremes.md`](lessons/L02-sum-average-and-extremes.md) | Hebrew lab brief (function-wrapper wording dropped; `## דף עזר` moved to the end; `text.count` note dropped as a Unit 6 forward reference) |
|  | Exercise | [`Accumulators_Starter.py`](exercises/Accumulators_Starter.py) | Warm-up: `total = 0` inside the loop |
|  | Exercise | [`Accumulators_Reference.py`](teacher/solutions/Accumulators_Reference.py) | Solutions, one function per task: warm-up, guided `expenses`, `donations` (`for`-loop filter), `donations_while` (parked for post-exam), `+=` shorthand, `min_max`, `temperatures` |
|  | Lesson | [`lessons/L02-sum-average-and-extremes/slides-he.pdf`](lessons/L02-sum-average-and-extremes/slides-he.pdf) | Hebrew slide deck (19 slides, NotebookLM, patched) |
|  | Lesson | [`lessons/L02-sum-average-and-extremes/slides-draft-he.html`](lessons/L02-sum-average-and-extremes/slides-draft-he.html) | Draft presentation-style slide deck (16 slides, animated, no invented theme, donations task uses the current `for`-loop filter, not `while`); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L02-sum-average-and-extremes-lab-he.docx`](assessment/L02-sum-average-and-extremes-lab-he.docx) (5 questions) · [`assessment/L02-sum-average-and-extremes-homework-he.docx`](assessment/L02-sum-average-and-extremes-homework-he.docx) (3 questions) | Plain-text worksheets; donations task uses the `for`-loop filter, not `while`; not yet teacher-reviewed; keys: [`teacher/L02-sum-average-and-extremes-lab-key-he.md`](teacher/L02-sum-average-and-extremes-lab-key-he.md) · [`teacher/L02-sum-average-and-extremes-homework-key-he.md`](teacher/L02-sum-average-and-extremes-homework-key-he.md) |
| **7.3** (Sun 9 May 2027) Roll the Dice | Lesson | [`teacher/L03-roll-the-dice-notes.md`](teacher/L03-roll-the-dice-notes.md) | Lesson plan; post-exam date confirmed 2026-12-30, standalone meeting |
|  | Exercise | [`lessons/L03-roll-the-dice.md`](lessons/L03-roll-the-dice.md) | Hebrew lab brief |
|  | Exercise | [`Random_Starter.py`](exercises/Random_Starter.py) | Bonus: `randint` called twice |
|  | Exercise | [`Random_Reference.py`](teacher/solutions/Random_Reference.py) | Solutions and checkpoint A, one function per task: warm-up, double dice, `randint` / `randrange` / `random.random()`, `random_walk`, `dice_stats`, `guess_game` |
|  | Lesson | [`lessons/L03-roll-the-dice/slides-he.pdf`](lessons/L03-roll-the-dice/slides-he.pdf) | Hebrew slide deck (19 slides, NotebookLM, patched) |
|  | Lesson | [`lessons/L03-roll-the-dice/slides-draft-he.html`](lessons/L03-roll-the-dice/slides-draft-he.html) | Draft presentation-style slide deck (animated, no invented theme); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L03-roll-the-dice-lab-he.docx`](assessment/L03-roll-the-dice-lab-he.docx) (5 questions) · [`assessment/L03-roll-the-dice-homework-he.docx`](assessment/L03-roll-the-dice-homework-he.docx) (3 questions) | Plain-text worksheets; not yet teacher-reviewed; keys: [`teacher/L03-roll-the-dice-lab-key-he.md`](teacher/L03-roll-the-dice-lab-key-he.md) · [`teacher/L03-roll-the-dice-homework-key-he.md`](teacher/L03-roll-the-dice-homework-key-he.md) |
| **P9** (7 Feb 2027) **Q3 quiz** | Assessment | [`assessment/q3-quiz-he.html`](assessment/q3-quiz-he.html) (5 questions, 20 points) | Added 2026-12-30; administered at the end of P9 (`units/u8-functions-parameters`'s addendum meeting), not its own Unit 7 slot; key: [`teacher/q3-quiz-key-he.md`](teacher/q3-quiz-key-he.md) |
| **All** | Extra | [`Extra_Practice_he.md`](exercises/Extra_Practice_he.md) | Take-home pack (18 exercises from the ministry material, no class minutes) |

Phase 5 (ministry alignment): the decks predate some changes. The lesson notes are the current plan; items without a slide are shown live (see the "Deck" paragraph in each note).
