# Unit 1 — Introduction to Python

Python A, Grade 7 · 1 lesson: the Hebrew lab brief is the lesson page, the Hebrew slide deck is a PDF beside it. Official scope: [`unit-strategy.md`](unit-strategy.md).

[Back to the ordered table of contents](../../CONTENTS.md) · [Repository home](../../README.md)

## Start here

| I want to… | Open |
|---|---|
| Read the unit's official scope, topics and hours | [`unit-strategy.md`](unit-strategy.md) |
| Read the background paper | *not yet added* (see below) |
| See the lesson sequence, minutes and status | [`unit-plan.md`](unit-plan.md) |
| Open a lesson (Hebrew lab brief + slide deck) | [Lessons in teaching order](#lessons-in-teaching-order) |
| Get the student starter code | [`exercises/`](exercises) |
| Plan a lesson, see solutions, answer keys, run of show (**teacher-only, do not distribute**) | [`teacher/`](teacher) |
| See external reviews | [`docs/reviews/`](../../docs/reviews/README.md) (no per-unit `feedback/` folder) |

## Background paper: go straight to a statement

The unit's background paper (`background-paper.md`) is **not yet added**; it is to be supplied by the owner and copied in unchanged. Until then the official scope per topic is in [`unit-strategy.md`](unit-strategy.md) and the ministry traceability is in [`docs/ministry-program/`](../../docs/ministry-program/README.md). There are no anchors to link, so the statement table is omitted.

## Lessons in teaching order

| # | Lesson (Hebrew lab brief as `.md`; HTML deck; slide PDF) | Level (theory / practice min) | Review status |
|---|---|---|---|
| 1 | **Unit 1.1 — Introduction to Python** · My First Program<br>[md](lessons/L01-my-first-program.md) · [html](lessons/L01-my-first-program.html) · [slides PDF](lessons/L01-my-first-program/slides-he.pdf) · [slide deck draft](lessons/L01-my-first-program/slides-draft-he.html) | 45 / 45 | Approved by the teacher |

The `.html` decks are generated from the `.md` lesson pages by [`tools/lesson-decks/`](../../tools/lesson-decks/README.md); they have not been reviewed by the teacher. GitHub shows `.html` as source: open a downloaded copy in a browser.

## Teacher-only material (do not distribute)

| File | What it is |
|---|---|
| [`teacher/L01-my-first-program-addendum-he.md`](teacher/L01-my-first-program-addendum-he.md) | Addendum page for taught classes |
| [`teacher/L01-my-first-program-notes.md`](teacher/L01-my-first-program-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/solutions/`](teacher/solutions) | 3 reference solutions (`*_Reference.py` and extras) |

## Status and open checks

- 1 of 1 lesson approved by the teacher (the addendum, where present, is outside the official meetings).
- Background paper: not yet added. The anchor-link check cannot run for this unit until it exists.
- HTML decks: generated from the lab briefs, checked in a browser for layout and printing on one sample deck only; not reviewed by the teacher.
- Ministry alignment: see [`docs/ministry-program/`](../../docs/ministry-program/README.md) and [`deck-sheet-backlog.md`](../../docs/ministry-program/deck-sheet-backlog.md) for open deck and sheet items.

## Detailed materials index

Unit scope and meeting breakdown: [`unit-strategy.md`](unit-strategy.md)

## Meetings and materials

| Meeting | Type | File | What it is |
|---|---|---|---|
| **Unit** | Strategy | [`unit-strategy.md`](unit-strategy.md) | Official scope, topics, hours and the meeting breakdown |
| **1.1** My First Program | Lesson | [`teacher/L01-my-first-program-notes.md`](teacher/L01-my-first-program-notes.md) | Lesson plan following the 20 slides, timing, misconceptions, assessment evidence |
|  | Lesson | [`lessons/L01-my-first-program/slides-he.pdf`](lessons/L01-my-first-program/slides-he.pdf) | Hebrew slides taught in class (20 slides, made in NotebookLM; predates the ministry-naming standard, not regenerated; slides 14, 15, 18 code-corrected) |
|  | Lesson | [`lessons/L01-my-first-program/slides-draft-he.html`](lessons/L01-my-first-program/slides-draft-he.html) | Draft presentation-style slide deck (17 slides, animated, no invented theme); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Exercise | [`lessons/L01-my-first-program.md`](lessons/L01-my-first-program.md) | Hebrew lab brief: countdown, errors, `cheer()`, inside/outside, countdown challenge, exit mission |
|  | Exercise | [`Countdown_Starter.py`](exercises/Countdown_Starter.py) | Backup countdown for the countdown challenge, if a student's `countdown.py` is missing |
|  | Exercise | [`Countdown_Reference.py`](teacher/solutions/Countdown_Reference.py) | Countdown challenge solution (`count_down()`) |
|  | Exercise | [`FirstProgram_Reference.py`](teacher/solutions/FirstProgram_Reference.py) | Exit mission model (`introduce_me()`); it has no starter file, by design |
|  | Exercise | [`BusinessCard_Reference.py`](teacher/solutions/BusinessCard_Reference.py) | Mandatory business card in a star frame (ministry task 4), take-home |
|  | Addendum | [`teacher/L01-my-first-program-addendum-he.md`](teacher/L01-my-first-program-addendum-he.md) | One page for taught classes: algorithm, `\n`/`\t`, business card, פעולה, call before `def` |
|  | Assessment | [`assessment/L01-my-first-program-lab-he.docx`](assessment/L01-my-first-program-lab-he.docx) (5 questions) · [`assessment/L01-my-first-program-homework-he.docx`](assessment/L01-my-first-program-homework-he.docx) (3 questions) | Plain-text worksheets (no boxes/tables/printed points), write-new-code only, no `def` tasks; not yet teacher-reviewed; keys: [`teacher/L01-my-first-program-lab-key-he.md`](teacher/L01-my-first-program-lab-key-he.md) · [`teacher/L01-my-first-program-homework-key-he.md`](teacher/L01-my-first-program-homework-key-he.md) |
