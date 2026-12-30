# Unit 3 — Variables, Input/Output & Arithmetic

Python A, Grade 7 · 4 academic hours = 2 meetings = 180 minutes (45 theory / 135 practice). 2 lessons: the Hebrew lab brief is the lesson page, the Hebrew slide deck is a PDF beside it. Official scope: [`unit-strategy.md`](unit-strategy.md).

[Back to the ordered table of contents](../../CONTENTS.md) · [Repository home](../../README.md)

## Start here

| I want to… | Open |
|---|---|
| Read the unit's official scope, topics and hours | [`unit-strategy.md`](unit-strategy.md) |
| Read the background paper | *not yet added* (see below) |
| See the lesson sequence, minutes and status | [`unit-plan.md`](unit-plan.md) |
| Open a lesson (Hebrew lab brief + slide deck) | [Lessons in teaching order](#lessons-in-teaching-order) |
| Get the student starter code | [`exercises/`](exercises) |
| Print the 10-minute quiz or the practice mock test | [`assessment/`](assessment) |
| Plan a lesson, see solutions, answer keys, run of show (**teacher-only, do not distribute**) | [`teacher/`](teacher) |
| See external reviews | [`docs/reviews/`](../../docs/reviews/README.md) (no per-unit `feedback/` folder) |

## Background paper: go straight to a statement

The unit's background paper (`background-paper.md`) is **not yet added**; it is to be supplied by the owner and copied in unchanged. Until then the official scope per topic is in [`unit-strategy.md`](unit-strategy.md) and the ministry traceability is in [`docs/ministry-program/`](../../docs/ministry-program/README.md). There are no anchors to link, so the statement table is omitted.

## Lessons in teaching order

| # | Lesson (Hebrew lab brief as `.md`; HTML deck; slide PDF) | Level (theory / practice min) | Review status |
|---|---|---|---|
| 1 | **Unit 3.1 — Variables, Input/Output & Arithmetic** · Variables, Types and Input<br>[md](lessons/L01-variables-io.md) · [html](lessons/L01-variables-io.html) · [slides PDF](lessons/L01-variables-io/slides-he.pdf) · [slide deck draft](lessons/L01-variables-io/slides-draft-he.html) | 45 / 45 | Approved by the teacher |
| 2 | **Unit 3.2 — Variables, Input/Output & Arithmetic** · From Input to Result<br>[md](lessons/L02-from-input-to-result.md) · [html](lessons/L02-from-input-to-result.html) · [slides PDF](lessons/L02-from-input-to-result/slides-he.pdf) · [30-min deck (5 slides)](lessons/L02-from-input-to-result/consolidation-deck-he.html) · [full slide deck draft](lessons/L02-from-input-to-result/slides-draft-he.html) | 0 / 90 | Approved by the teacher |

The `.html` decks are generated from the `.md` lesson pages by [`tools/lesson-decks/`](../../tools/lesson-decks/README.md); they have not been reviewed by the teacher. GitHub shows `.html` as source: open a downloaded copy in a browser.

## Teacher-only material (do not distribute)

| File | What it is |
|---|---|
| [`teacher/L01-variables-io-notes.md`](teacher/L01-variables-io-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L02-from-input-to-result-notes.md`](teacher/L02-from-input-to-result-notes.md) | Lesson notes: minute-by-minute plan |
| [`teacher/L02-from-input-to-result-recap-he.md`](teacher/L02-from-input-to-result-recap-he.md) | Hebrew recap script |
| [`teacher/L02-from-input-to-result-run-of-show-he.md`](teacher/L02-from-input-to-result-run-of-show-he.md) | Run of show with slide numbers |
| [`teacher/L02-lab20-key-he.md`](teacher/L02-lab20-key-he.md) | Key for the 20-minute lab sheet (`lessons/L02-from-input-to-result/lab20-sheet-he.html`) |
| [`teacher/L02-consolidation-deck-notes-he.md`](teacher/L02-consolidation-deck-notes-he.md) | Notes and answers for the 5-slide Unit 3 summary deck (types, `input()`, operators) |
| [`teacher/u3-lab-sheets-key-he.pdf`](teacher/u3-lab-sheets-key-he.pdf) | Answer key |
| [`teacher/u3-quiz-key-he.pdf`](teacher/u3-quiz-key-he.pdf) | Key and scoring for the 10-minute quiz ([docx](teacher/u3-quiz-key-he.docx)) |
| [`teacher/u3-mock-test-key-he.pdf`](teacher/u3-mock-test-key-he.pdf) | Key for the practice mock test ([docx](teacher/u3-mock-test-key-he.docx)) |
| [`teacher/u3-homework-nov29-key-he.docx`](teacher/u3-homework-nov29-key-he.docx) | Key and scoring for the 20-question homework (29 Nov) |
| [`teacher/u3-review-quiz-nov29-key-he.docx`](teacher/u3-review-quiz-nov29-key-he.docx) | Key and scoring for the 10-question review quiz (29 Nov) |
| [`teacher/solutions/`](teacher/solutions) | 4 reference solutions (`*_Reference.py` and extras) |

## Status and open checks

- 2 of 2 lessons approved by the teacher (the addendum, where present, is outside the official meetings).
- Background paper: not yet added. The anchor-link check cannot run for this unit until it exists.
- HTML decks: generated from the lab briefs, checked in a browser for layout and printing on one sample deck only; not reviewed by the teacher.
- Ministry alignment: see [`docs/ministry-program/`](../../docs/ministry-program/README.md) and [`deck-sheet-backlog.md`](../../docs/ministry-program/deck-sheet-backlog.md) for open deck and sheet items.

## Review materials for 29 Nov 2026

Added 24 Nov 2026, after 3.2 was taught as a lecture only (types, `input()`/`print()`, `* / - + // %`; the lab and the Q1 quiz moved to 29 Nov). Both are student-facing Hebrew `.docx` files in [`assessment/`](assessment), black and white, no computer. Answer keys are in `teacher/` (below).

| File | What it is |
|---|---|
| [`assessment/u3-homework-nov29-students-he.docx`](assessment/u3-homework-nov29-students-he.docx) | 20-question homework, 5 points each: types (including a name/value/type table), operators with two word problems, variables and trace tables, `input()`/`print()` output prediction, three write-your-own-code questions. No "complete the broken line" questions. Single characters use single quotes and the type `char`. |
| [`assessment/u3-review-quiz-nov29-students-he.docx`](assessment/u3-review-quiz-nov29-students-he.docx) | 10-question review quiz, 2 points each, one A4 sheet printed on both sides. Time (20 minutes) is a default. |

Neither uses `int(input())` (text input only) or `**`. The 5-slide summary deck for the same lesson is [`lessons/L02-from-input-to-result/consolidation-deck-he.html`](lessons/L02-from-input-to-result/consolidation-deck-he.html).

### In-class review package for 29 Nov 2026 (deck + 5-question lab + 5-question quiz)

A second, self-contained set for the same meeting, sized so a struggling student scores about 50%, an average student about 75%, and a strong student about 95% (the design and partial-credit rubric are in each teacher key). This is an alternative to the homework/review-quiz pair above, not a replacement for the approved [`assessment/u3-quiz-students-he.pdf`](assessment/u3-quiz-students-he.pdf); the teacher picks which to run.

| File | What it is |
|---|---|
| [`lessons/L02-from-input-to-result/review-deck-nov29-he.html`](lessons/L02-from-input-to-result/review-deck-nov29-he.html) | 5-slide, 30-minute review deck (types/naming, input/output, operators, the swap trace-table trap + `temp` fix, packing worked example); teacher notes: [`teacher/L02-review-deck-nov29-notes-he.md`](teacher/L02-review-deck-nov29-notes-he.md) |
| [`assessment/lab-exercise-nov29-he.html`](assessment/lab-exercise-nov29-he.html) ([PDF](assessment/lab-exercise-nov29-he.pdf)) | 5-task, 100-point lab (run+explain and write-code tasks, increasing difficulty); key and scoring profile: [`teacher/lab-exercise-nov29-key-he.md`](teacher/lab-exercise-nov29-key-he.md) |
| [`assessment/quiz-5q-nov29-he.html`](assessment/quiz-5q-nov29-he.html) ([PDF](assessment/quiz-5q-nov29-he.pdf)) | 5-question, 20-point quiz (20 minutes, no computer); key and scoring profile: [`teacher/quiz-5q-nov29-key-he.md`](teacher/quiz-5q-nov29-key-he.md) |

None of these three have been reviewed by the teacher yet.

## Unit 3 quiz and mock test

A 10-minute written quiz (no computer, 20 points, five questions of 4 points) for the start of the lesson on **22 Nov 2026**, before the lesson goes on to the input/output commands. Questions: types (4 values), legal variable names (circle), order of operations with and without parentheses (`+ - *` only), a two-variable trace table (`a = b` then `b = a`), and a packing question using only `* - /` (no `%` or `//`, changed 21 Nov) with a small operator key on the page. It uses no `input()`, because input is taught after the quiz. Sheet: [`assessment/u3-quiz-students-he.pdf`](assessment/u3-quiz-students-he.pdf); key: [`teacher/u3-quiz-key-he.pdf`](teacher/u3-quiz-key-he.pdf) ([docx](teacher/u3-quiz-key-he.docx)). The mock test still uses `//` and `%` (not yet aligned with the quiz). The quiz sheet exists only as the PDF the teacher approved; its Word source was edited by the teacher and is not in the repo.

The **mock test** ([`assessment/u3-mock-test-students-he.pdf`](assessment/u3-mock-test-students-he.pdf), [docx](assessment/u3-mock-test-students-he.docx)) has the same five questions with different numbers and wording, for students to practice on (uploaded to Mashov Morim by the teacher). It names no class, and shows "10 minutes" and "20 points". Question 1 there is circling the type from `int, float, str, bool` instead of writing it; the quiz's Question 1 is the write-in version. Key: [`teacher/u3-mock-test-key-he.pdf`](teacher/u3-mock-test-key-he.pdf) ([docx](teacher/u3-mock-test-key-he.docx)). Neither has been given to students yet and no results exist.

## Detailed materials index

4 academic hours = 2 meetings = 180 minutes (45 theory / 135 practice).

## Meetings and materials

| Meeting | Type | File | What it is |
|---|---|---|---|
| **Unit** | Strategy | [`unit-strategy.md`](unit-strategy.md) | Official scope, topics, hours and the meeting breakdown |
| **3.1** Variables, Types and Input | Lesson | [`teacher/L01-variables-io-notes.md`](teacher/L01-variables-io-notes.md) | Lesson plan: variables as boxes, reassignment and trace tables, four types, friendly output, input and conversion |
|  | Exercise | [`lessons/L01-variables-io.md`](lessons/L01-variables-io.md) | Hebrew lab brief: landing log, ID card, types detective, turtle square |
|  | Exercise | [`lessons/L01-variables-io/lab-sheet-he.pdf`](lessons/L01-variables-io/lab-sheet-he.pdf) | Printable student lab sheet, one sheet both sides, large print, 3 tasks (about 20 minutes: what students can finish): `//` and `%`, swap, packing calculator, plus a star task. Two question types only: run the code, write the output and explain why; write code that does X |
|  | Exercise | [`Variables_Starter.py`](exercises/Variables_Starter.py) | Landing log for the trace-table warm-up. This is the only starter of 3.1: tasks 1-3 are written from scratch |
|  | Exercise | [`Variables_Reference.py`](teacher/solutions/Variables_Reference.py) | Solutions, one function per item: the landing log, the warm-up extras (multiple assignment, conversion) and tasks 1-3 |
|  | Lesson | [`lessons/L01-variables-io/slides-he.pdf`](lessons/L01-variables-io/slides-he.pdf) | Hebrew slides (22 slides, made in NotebookLM from 15; 7 question/answer slides added, footers added) |
|  | Lesson | [`lessons/L01-variables-io/slides-draft-he.html`](lessons/L01-variables-io/slides-draft-he.html) | Draft presentation-style slide deck (18 slides, animated, no invented theme); not yet teacher-reviewed, not a replacement for `slides-he.pdf` unless approved |
|  | Assessment | [`assessment/L01-variables-io-lab-he.docx`](assessment/L01-variables-io-lab-he.docx) (5 questions) · [`assessment/L01-variables-io-homework-he.docx`](assessment/L01-variables-io-homework-he.docx) (3 questions) | Plain-text worksheets, no functions; not yet teacher-reviewed; keys: [`teacher/L01-variables-io-lab-key-he.md`](teacher/L01-variables-io-lab-key-he.md) · [`teacher/L01-variables-io-homework-key-he.md`](teacher/L01-variables-io-homework-key-he.md) |
| **3.2** From Input to Result | Lesson | [`teacher/L02-from-input-to-result-notes.md`](teacher/L02-from-input-to-result-notes.md) | Lesson plan |
|  | Lesson | [`lessons/L02-from-input-to-result/slides-he.pdf`](lessons/L02-from-input-to-result/slides-he.pdf) | Hebrew slides (22 slides, made in NotebookLM; slides 5, 10, 13, 15, 16 corrected, exit answer 22 added). Since the ministry alignment: skip slides 2-3 and 12-13, use the add-on deck |
|  | Lesson | [`lessons/L02-from-input-to-result/addon-slides-he.pdf`](lessons/L02-from-input-to-result/addon-slides-he.pdf) | 8 add-on slides for 15 Nov (the most that fit): 3.1 recap, `**`, swap, self-update (white background, question slide then answer slide) |
|  | Lesson | [`lessons/L02-from-input-to-result/slides-draft-he.html`](lessons/L02-from-input-to-result/slides-draft-he.html) | Draft presentation-style slide deck (15 slides, animated, no invented theme, rebuilt 2026-12-30 on the project's standard engine, lecture-only — no "run this file" slide); carries over `consolidation-deck-he.html`'s approved content but is not yet teacher-reviewed itself and is not a replacement for `slides-he.pdf`/`consolidation-deck-he.html` unless approved |
|  | Assessment | [`assessment/L02-from-input-to-result-lab-he.docx`](assessment/L02-from-input-to-result-lab-he.docx) (5 questions) · [`assessment/L02-from-input-to-result-homework-he.docx`](assessment/L02-from-input-to-result-homework-he.docx) (3 questions) | Plain-text worksheets, all 7 arithmetic operators + conversion + order of operations; not yet teacher-reviewed; keys: [`teacher/L02-from-input-to-result-lab-key-he.md`](teacher/L02-from-input-to-result-lab-key-he.md) · [`teacher/L02-from-input-to-result-homework-key-he.md`](teacher/L02-from-input-to-result-homework-key-he.md) |
|  | Lesson | [`teacher/L02-from-input-to-result-recap-he.md`](teacher/L02-from-input-to-result-recap-he.md), [`teacher/L02-from-input-to-result-run-of-show-he.md`](teacher/L02-from-input-to-result-run-of-show-he.md) | Hebrew recap script (5 min) and the minute-by-minute run of show with slide numbers |
|  | Exercise | [`lessons/L02-from-input-to-result.md`](lessons/L02-from-input-to-result.md) | Hebrew lab brief |
|  | Exercise | [`lessons/L02-from-input-to-result/lab-sheet-he.pdf`](lessons/L02-from-input-to-result/lab-sheet-he.pdf) | Printable student lab sheet, one sheet both sides, 45 minutes (about 35 minutes of tasks plus buffer). Two question types only: run the code, write the output and explain why; write code that does X, plus fast-finisher challenges |
|  | Exercise | [`u3-lab-sheets-key-he.pdf`](teacher/u3-lab-sheets-key-he.pdf) | One-page teacher key for both lab sheets: answers, timing, common mistakes. Built by [`tools/lab-sheet-builder/`](../../tools/lab-sheet-builder/README.md) |
|  | Exercise | [`lessons/L02-from-input-to-result/exit-check-he.png`](lessons/L02-from-input-to-result/exit-check-he.png) | Exit check |
|  | Exercise | [`Arithmetic_Starter.py`](exercises/Arithmetic_Starter.py) | Starter file (four operators) |
|  | Exercise | [`Arithmetic_Reference.py`](teacher/solutions/Arithmetic_Reference.py) | Reference for the Arithmetic lab: the interactive program with `//` and `%`, `**` and precedence, swap with `temp`, `score = score + 1` |
|  | Exercise | [`Packing_Starter.py`](exercises/Packing_Starter.py) | Packing calculator skeleton inside `def packing():` (two inputs, two prints, calculations left as TODO) |
|  | Exercise | [`Packing_Reference.py`](teacher/solutions/Packing_Reference.py) | Packing calculator solution, inside `def packing():` |

### Starter and reference pairs

| Starter (`exercises/`) | Reference (`solutions/`) |
|---|---|
| `Variables_Starter.py` (landing log) | `Variables_Reference.py` (`landing_log()` is the same code; also the extras and tasks 1-3) |
| `Arithmetic_Starter.py` | `Arithmetic_Reference.py` |
| `Packing_Starter.py` | `Packing_Reference.py` |
