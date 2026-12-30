# Unit 4 — Conditional Execution

Python A, Grade 7 · 6 academic hours = 3 meetings = 270 minutes (90 theory / 180 practice). 4 lesson pages across those 3 meetings — 4.1 and 4.2 are taught together in meeting 1 (one 90-minute session; the Boolean-expressions content didn't fit one lesson page/deck, so it is split for the materials, not the schedule): the Hebrew lab brief is the lesson page, the Hebrew slide deck is a PDF beside it. Official scope: [`unit-strategy.md`](unit-strategy.md).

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
| 1 (meeting 1) | **Unit 4.1 — Conditional Execution** · Boolean Expressions: Comparisons<br>[md](lessons/L01-comparisons.md) · [html](lessons/L01-comparisons.html) · [slides PDF](lessons/L01-comparisons/slides-he.pdf) (shared with 4.2) | 45 / 45 | Run-of-show approved; this lesson-number split not yet teacher-reviewed |
| 2 (meeting 1) | **Unit 4.2 — Conditional Execution** · Boolean Expressions: Connectives (`and`/`or`/`not`)<br>[md](lessons/L02-connectives.md) · [html](lessons/L02-connectives.html) · [slides PDF](lessons/L01-comparisons/slides-he.pdf) (shared with 4.1) | taught within the same 45 / 45 as 4.1 | Run-of-show approved; this lesson-number split not yet teacher-reviewed |
| 3 (meeting 2) | **Unit 4.3 — Conditional Execution** · `if` and `if/else` — the Simple Condition<br>[md](lessons/L03-if-else.md) · [html](lessons/L03-if-else.html) · [slides PDF](lessons/L03-if-else/slides-he.pdf) · [slide deck draft](lessons/L03-if-else/slides-draft-he.html) | 45 / 45 | Approved by the teacher |
| 4 (meeting 3) | **Unit 4.4 — Conditional Execution** · Compound Conditions, Nesting, the Rolling Condition<br>[md](lessons/L04-compound-conditions.md) · [html](lessons/L04-compound-conditions.html) · [slides PDF](lessons/L04-compound-conditions/slides-he.pdf) · [slide deck draft](lessons/L04-compound-conditions/slides-draft-he.html) | 0 / 90 | Approved v1 plan; Turtle cut and lab rebuilt 2026-12-30 for the exam-first re-plan (see the correction note at the top of the teacher notes) — not yet re-reviewed by the teacher |

The `.html` decks are generated from the `.md` lesson pages by [`tools/lesson-decks/`](../../tools/lesson-decks/README.md); they have not been reviewed by the teacher. GitHub shows `.html` as source: open a downloaded copy in a browser.

## Teacher-only material (do not distribute)

| File | What it is |
|---|---|
| [`teacher/L01-comparisons-notes.md`](teacher/L01-comparisons-notes.md) | Lesson notes: minute-by-minute plan — covers both 4.1 and 4.2 (one meeting) |
| [`teacher/L02-connectives-notes.md`](teacher/L02-connectives-notes.md) | Thin stub pointing into `L01-comparisons-notes.md` for the 4.2-relevant sections; not yet its own full plan |
| [`teacher/L03-if-else-notes.md`](teacher/L03-if-else-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L04-compound-conditions-notes.md`](teacher/L04-compound-conditions-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L01-comparisons-lab-key-he.md`](teacher/L01-comparisons-lab-key-he.md) | Answer key and scoring for the 4.1 lab worksheet |
| [`teacher/L02-connectives-lab-key-he.md`](teacher/L02-connectives-lab-key-he.md) | Answer key and scoring for the 4.2 lab worksheet |
| [`teacher/L03-if-else-lab-key-he.md`](teacher/L03-if-else-lab-key-he.md) | Answer key and scoring for the 4.3 lab worksheet |
| [`teacher/L04-compound-conditions-lab-key-he.md`](teacher/L04-compound-conditions-lab-key-he.md) | Answer key and scoring for the 4.4 lab worksheet |
| [`teacher/q2-quiz-key-he.md`](teacher/q2-quiz-key-he.md) | Answer key and scoring for the Q2 quiz (closes Unit 4; administered at the start of Unit 5's P5 meeting) |
| [`teacher/L03-if-else-board-answers.md`](teacher/L03-if-else-board-answers.md) | Reveal content for `lessons/L03-if-else.html`'s in-class board mode (keypress/click to reveal); sourced from the notes above, never printed or shown to students |
| [`teacher/solutions/`](teacher/solutions) | 5 reference solutions (`*_Reference.py` and extras) |

## Status and open checks

- 3 of 3 meetings approved by the teacher; 4 lesson pages across them (4.1 and 4.2 share meeting 1). The split of the former combined 4.1 page into 4.1 (comparisons) + 4.2 (connectives) is mechanical/content-preserving but not yet itself teacher-reviewed as a split (the addendum, where present, is outside the official meetings).
- Background paper: not yet added. The anchor-link check cannot run for this unit until it exists.
- HTML decks: generated from the lab briefs, checked in a browser for layout and printing on one sample deck only; not reviewed by the teacher.
- Ministry alignment: see [`docs/ministry-program/`](../../docs/ministry-program/README.md) and [`deck-sheet-backlog.md`](../../docs/ministry-program/deck-sheet-backlog.md) for open deck and sheet items.

## Detailed materials index

6 academic hours = 3 meetings = 270 minutes (90 theory / 180 practice).

## Meetings and materials

| Meeting | Type | File | What it is |
|---|---|---|---|
| **Unit** | Extra practice | [`exercises/Extra_Practice.md`](exercises/Extra_Practice.md) | Take-home pack, 0 class minutes, with ministry source references |
| **Unit** | Strategy | [`unit-strategy.md`](unit-strategy.md) | Official scope, topics, hours and the meeting breakdown |
| **4.1 + 4.2** Boolean Expressions (comparisons; `and` / `or` / `not`) — one meeting | Lesson | [`teacher/L01-comparisons-notes.md`](teacher/L01-comparisons-notes.md) | Lesson plan (covers both 4.1 and 4.2) |
|  | Lesson | [`teacher/L02-connectives-notes.md`](teacher/L02-connectives-notes.md) | Thin stub pointing into the plan above for the 4.2-relevant sections |
|  | Exercise | [`lessons/L01-comparisons.md`](lessons/L01-comparisons.md) | Hebrew lab brief — 4.1, comparisons |
|  | Exercise | [`lessons/L02-connectives.md`](lessons/L02-connectives.md) | Hebrew lab brief — 4.2, connectives |
|  | Exercise | [`Booleans_Starter.py`](exercises/Booleans_Starter.py) | Trace warm-up (shared) |
|  | Exercise | [`Booleans_Reference.py`](teacher/solutions/Booleans_Reference.py) | Solutions, one function per task (and the `not` demo) |
|  | Lesson | [`lessons/L01-comparisons/slides-he.pdf`](lessons/L01-comparisons/slides-he.pdf) | Hebrew slide deck (23 slides, NotebookLM, patched); shared, not yet split between 4.1/4.2 |
|  | Lesson | [`lessons/L01-comparisons/slides-draft-he.html`](lessons/L01-comparisons/slides-draft-he.html) (4.1) · [`lessons/L02-connectives/slides-draft-he.html`](lessons/L02-connectives/slides-draft-he.html) (4.2) | Draft presentation-style slide decks, animated, ministry-named; not yet teacher-reviewed |
|  | Assessment | [`assessment/L01-comparisons-lab-he.docx`](assessment/L01-comparisons-lab-he.docx) (4.1, five questions, **rebuilt 2026-12-30 from six**) · [`assessment/L02-connectives-lab-he.docx`](assessment/L02-connectives-lab-he.docx) (4.2, five questions, **rebuilt 2026-12-30**) | No printed time budget (at least 45 min of active work each, hand-in at the teacher's discretion) and no printed points (scoring is teacher-internal, in the key), plain A4 lab worksheets (Word `.docx`, no page-count requirement; no boxes/tables/ruled lines — only the headline and name/date fields are formatted; every title is pure Hebrew for correct right-to-left rendering); each question a Hebrew word-problem the student writes, runs and tests on the lab computer, then writes in the blank space below it — no debug/fix-the-code tasks; **not yet re-reviewed by the teacher since the rebuild**; keys: [`teacher/L01-comparisons-lab-key-he.md`](teacher/L01-comparisons-lab-key-he.md) · [`teacher/L02-connectives-lab-key-he.md`](teacher/L02-connectives-lab-key-he.md) |
|  | Assessment | [`assessment/L01-comparisons-homework-he.docx`](assessment/L01-comparisons-homework-he.docx) (4.1, three questions) · [`assessment/L02-connectives-homework-he.docx`](assessment/L02-connectives-homework-he.docx) (4.2, three questions) | New 2026-12-30, same plain-text standard as the labs, take-home; not yet teacher-reviewed; keys: [`teacher/L01-comparisons-homework-key-he.md`](teacher/L01-comparisons-homework-key-he.md) · [`teacher/L02-connectives-homework-key-he.md`](teacher/L02-connectives-homework-key-he.md) |
| **4.3** `if` and `if/else`, digits with `//` and `%`, max of two | Lesson | [`teacher/L03-if-else-notes.md`](teacher/L03-if-else-notes.md) | Lesson plan |
|  | Exercise | [`lessons/L03-if-else.md`](lessons/L03-if-else.md) | Hebrew lab brief |
|  | Exercise | [`Decisions_Starter.py`](exercises/Decisions_Starter.py) | Delivery trace warm-up |
|  | Exercise | [`ScoreBug_Starter.py`](exercises/ScoreBug_Starter.py) | Program with three kinds of bugs to fix one at a time |
|  | Exercise | [`Decisions_Reference.py`](teacher/solutions/Decisions_Reference.py) | Solutions, one function per task |
|  | Exercise | [`ScoreBug_Reference.py`](teacher/solutions/ScoreBug_Reference.py) | The fixed ScoreBug program (pairs with `ScoreBug_Starter.py`) |
|  | Lesson | [`lessons/L03-if-else/slides-he.pdf`](lessons/L03-if-else/slides-he.pdf) | Hebrew slide deck (25 slides, NotebookLM, patched) |
|  | Lesson | [`lessons/L03-if-else/slides-draft-he.html`](lessons/L03-if-else/slides-draft-he.html) | Draft presentation-style slide deck (17 slides, animated, same engine as 4.1/4.2); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L03-if-else-lab-he.docx`](assessment/L03-if-else-lab-he.docx) (five questions, **rebuilt 2026-12-30 from four**) | Same plain layout/format as the 4.1/4.2 labs (no boxes/tables/ruled lines, no printed time budget or points, write-new-code-only questions); the approved plan's "find the bugs" `ScoreBug` task is a teacher-led board demo, not a hand-in question; **not yet re-reviewed since the rebuild**; key: [`teacher/L03-if-else-lab-key-he.md`](teacher/L03-if-else-lab-key-he.md) |
|  | Assessment | [`assessment/L03-if-else-homework-he.docx`](assessment/L03-if-else-homework-he.docx) (three questions) | New 2026-12-30, same plain-text standard, take-home; not yet teacher-reviewed; key: [`teacher/L03-if-else-homework-key-he.md`](teacher/L03-if-else-homework-key-he.md) |
| **4.4** Compound, nested and rolling `elif` conditions (Turtle deferred post-exam, 2026-12-30) | Lesson | [`teacher/L04-compound-conditions-notes.md`](teacher/L04-compound-conditions-notes.md) | Lesson plan, including the checkpoint |
|  | Exercise | [`lessons/L04-compound-conditions.md`](lessons/L04-compound-conditions.md) | Hebrew lab brief |
|  | Exercise | [`Shapes_Starter.py`](exercises/Shapes_Starter.py) · [`Shapes_Reference.py`](teacher/solutions/Shapes_Reference.py) | The original Turtle-based Task 2 pair — **not used while Turtle is deferred**; parked for the post-exam Turtle refresher |
|  | Exercise | [`Conditions_Reference.py`](teacher/solutions/Conditions_Reference.py) | Solutions to all 4.4 tasks, one function per task (`classify_shape()` is Task 2 as actually taught; `draw_shape()` is the parked Turtle version) |
|  | Lesson | [`lessons/L04-compound-conditions/slides-he.pdf`](lessons/L04-compound-conditions/slides-he.pdf) | Hebrew slide deck (16 slides, NotebookLM, patched) — **pre-alignment**, still shows the Turtle task; see [`deck-sheet-backlog.md`](../../docs/ministry-program/deck-sheet-backlog.md) |
|  | Lesson | [`lessons/L04-compound-conditions/slides-draft-he.html`](lessons/L04-compound-conditions/slides-draft-he.html) | Draft presentation-style slide deck (20 slides, animated, same engine as 4.1/4.2, Turtle-free and `not`-free per the exam-first trim); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L04-compound-conditions-lab-he.docx`](assessment/L04-compound-conditions-lab-he.docx) (five questions, **rebuilt 2026-12-30 from four**) | Same plain layout/format as the other Unit 4 labs (no boxes/tables/ruled lines, no printed time budget or points, write-new-code-only questions, Turtle-free, `not`-free); **not yet re-reviewed since the rebuild**; key: [`teacher/L04-compound-conditions-lab-key-he.md`](teacher/L04-compound-conditions-lab-key-he.md) |
|  | Assessment | [`assessment/L04-compound-conditions-homework-he.docx`](assessment/L04-compound-conditions-homework-he.docx) (three questions) | New 2026-12-30, same plain-text standard, take-home, Turtle-free, `not`-free; not yet teacher-reviewed; key: [`teacher/L04-compound-conditions-homework-key-he.md`](teacher/L04-compound-conditions-homework-key-he.md) |

## Unit 4 quiz (Q2)

Added 2026-12-30 (exam-first re-plan). A 15-minute written quiz (no computer, 20 points, five questions of 4 points — same boxed/bordered HTML style as Unit 3's Q1, a different artifact type from the plain-layout lab worksheets above) closing the whole unit: one question per lesson (4.1 comparisons, 4.2 `and`/`or`/`not`, 4.3 `if`/`else`, 4.4 compound and rolling conditions — two questions). It is **administered at the end of Unit 5's P5 meeting** (17 Jan 2027), right after 4.4, not in a Unit 4 meeting — there wasn't a spare Unit 4 slot left to give it its own time. Sheet: [`assessment/q2-quiz-he.html`](assessment/q2-quiz-he.html); key: [`teacher/q2-quiz-key-he.md`](teacher/q2-quiz-key-he.md).
