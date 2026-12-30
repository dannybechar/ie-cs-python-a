# Plan to the mafmar exam — Python A, Monday 15 March 2027

Source of scope: [`ministry-source/focus-python-a-tashpaz-he.pdf`](ministry-source/focus-python-a-tashpaz-he.pdf) (the תשפ"ז focus document). Course status: [`../class-progress.md`](../class-progress.md), [`../course-map.md`](../course-map.md).
Status: **approved by the teacher on 18 Nov 2026; P4 onward re-planned 30 Dec 2026** after 4.1/4.2 split into two meetings and the 27 Dec meeting was lost. Applies to Grade 7 and Grade 8 (same point in the course).

> **Correction, 30 Dec 2026 (later the same day):** the teacher has confirmed Turtle combined with conditions/loops/algorithms **will** be on the mafmar exam, contrary to the "excluded" column below (which is not updated — it reflects how the focus document was read before this correction). No lesson was changed because of this: 4.4, 5.1/5.2, 7.1/7.2 and the P9 functions addendum stay Turtle-free, same as before. Instead, Turtle-combined practice was added to the pre-exam review meetings only — P10's mixed lab, the T2/R1/R2 tests, and P11's gap-closing stub. See `../course-map.md`'s coverage-gap table and `../units/u5-loops/teacher/` (P10/R1/R2 files) for what was actually added.

## 1. What is on the exam (from the focus document)

| Focus ch. | On the exam | Excluded (red) | Repo meetings |
|---|---|---|---|
| 1 | print (simple, compound); documentation, naming, file names; function structure and call; function with no parameters and no return value | — | 1.1, 8.2 (trimmed) |
| 2 | Turtle library, window coordinates, **basic** Turtle commands | — | 2.1–2.3 (taught) |
| 3 | variables, `input`, types and assignment, arithmetic, `%` and `//` | variables with Turtle | 3.1, 3.2 |
| 4 | Boolean conditions, `if`, `if/else`, `and`/`or`, `elif` | `not` (struck out), conditions with Turtle | 4.1–4.3 |
| 5 | `for` with a fixed count | `while`, nested loops, loops with Turtle | 5.1, 5.2 |
| 6 | — | Strings: whole chapter | — |
| 7 | counter, accumulator | random number, algorithms with Turtle | 7.1, 7.2 |
| 8 | function with no return value (as in ch. 1) | `global`, parameters, Turtle functions: whole chapter | 8.2 only |
| 9 | — | Event-driven: whole chapter | — |

**Consequence:** of the 31 meetings, only about 12 carry exam material. Units 6, 9 and most of 8, plus 5.3, 5.4 and 7.3, are not examined on 15 Mar.

## 2. Calendar

Sundays from 22 Nov to 14 Mar, skipping 6 Dec (Hanukkah) and **27 Dec (meeting lost, not rescheduled)**: **15 meetings** (was 16). The 14 Mar meeting is the day before the exam.
3.2 was **not** taught on 15 Nov (teacher's correction, 18 Nov): it moved to 22 Nov with the Q1 quiz lab moving again to 29 Nov, using the one flex slot. 4.1/4.2 then took two meetings instead of the one planned here, and 27 Dec was lost outright — two more unbudgeted losses, absorbed in the P4-onward re-plan below (30 Dec) by merging 5.2 into 5.1 and shortening both rehearsals to a half-exam plus immediate review. Exam length and room are still not confirmed.

## 3. The plan

Phases: **A** teach exam material (P1–P6) · **B** full-scope tests and gap closing (P7–P9) · **C** exam rehearsal and final preparation (P10–P13).

Rows up to P2b are as actually taught (`class-progress.md`); P3 onward is the 30 Dec 2026 re-plan.

| # | Sunday | Content | Assessment / practice |
|---:|---|---|---|
| P1 | 22 Nov ✅ | 3.2 Input/Output & Arithmetic, first teaching of `input()` (lecture only; lab/quiz slipped to P1b) | — |
| P1b | 29 Nov ✅ | Unit 3 review + lab | **Quiz Q1** (variables) |
| P2 | 13 Dec ✅ | 4.1 Boolean expressions — comparisons | Trace-table warm-up |
| P2b | 20 Dec ✅ | 4.2 Boolean expressions — `and`/`or`/`not` (connectives) | Exit ticket |
| P3 | 3 Jan | 4.3 `if`, `if/else` | Written exit ticket |
| P4 | 10 Jan | 4.4 compound conditions, nesting, `elif`; Turtle part cut (not examined) | Trace-table warm-up |
| P5 | 17 Jan | 5.1 `for` and `range`, loop variable, running total, **with 5.2's range-with-a-step folded in as a short extension** | **Quiz Q2** (15 min, Unit 4) |
| P6 | 24 Jan | Mixed lab: ch. 3, 4, 5 together (45 min) | **Test T1** (45 min, Units 3–5) |
| P7 | 31 Jan | T1 feedback (15 min) + 7.1 counter | Exit ticket |
| P8 | 7 Feb | 7.2 accumulator, average, minimum and maximum | Trace-table warm-up |
| P9 | 14 Feb | Functions in exam scope: structure, call, no parameters, no return, naming and documentation (8.2 trimmed) | **Quiz Q3** (15 min, Unit 7) |
| P10 | 21 Feb | Mixed lab across all examined chapters | **Test T2** (60 min, all examined chapters, mafmar format) |
| P11 | 28 Feb | T2 feedback and gap closing by weak topic (the former flex slot, reused again) | Short retake quizzes by topic |
| P12 | 7 Mar | — | **Rehearsal R1**: half-exam under conditions (45 min) + immediate review (45 min) |
| P13 | 14 Mar | Review, aids sheet, logistics, quick-fire questions per chapter, Q&A, folded into the same meeting as R2. **No new material** | **Rehearsal R2**: half-exam under conditions (45 min) |

Totals: 8 meetings of new material before 15 Mar (3.2, 4.3, 4.4, 5.1+5.2, 7.1, 7.2, functions), 2 tests (T1, T2), 3 quizzes (Q1–Q3), 2 half-length rehearsals (each paired with its own review in the same meeting), 1 gap-closing meeting.

**Trade-off:** both rehearsals are now 45-minute half-exams instead of full 90-minute simulations, each immediately followed by review rather than reviewed the following week. This recovers the 3 meetings the deficit required; the alternative was keeping one full-length rehearsal and cutting P11's gap-closing time instead. Flag for the teacher to confirm.

## 4. Rules of the plan

- **Exam-first order:** nothing out of scope is taught before 15 Mar. Meetings 5.3, 5.4, 6.1–6.4, 7.3, 8.1, 8.3, 8.4 and 9.1–9.6 (16 meetings) move to **after the exam**, from 21 Mar. The school year then has about 11–14 Sundays for them, so merging will be needed. That is a later decision.
- **Trim, don't extend:** 5.1–5.2 and 8.2 are compressed to exam scope. Official unit minutes (Unit 5: 360, Unit 8: 360) are not met before the exam; the remainder is taught afterwards.
- **If a Sunday is lost:** there is no flex slot left — it was used once when 3.2 moved to 22 Nov, then again when 4.1/4.2 took two meetings, and a third time when 27 Dec was lost outright. All three are now absorbed in the P3-onward re-plan (30 Dec) by folding 5.2 into 5.1 and halving both rehearsals. **No further slack remains**: a fourth lost Sunday means cutting a quiz or the gap-closing meeting (P11).
- **Past exams:** use only items inside the focus. The index of past exams is in [`ministry-source/exam-index-python-a-he.pdf`](ministry-source/exam-index-python-a-he.pdf) (links only, so the teacher must download them). Older exams can include `while`, strings or functions with parameters; mark or replace those items before use. Check the aids sheet (דף עזר) of the relevant year.
- **Pass line before rehearsal:** T2 average and a per-chapter table decide what P12 covers.

## 5. Open questions

1. Exam length and the exact format (parts, points) are not in the repo: confirm from the Ministry's circular or the exam index.
2. Are Turtle loops within "basic Turtle commands" in chapter 2? The focus excludes Turtle in chapters 3, 4, 5 and 7 but chapter 2 allows basic commands. I plan to keep Turtle to the Unit 2 commands only.
3. Is the `% `-and-`//` content in 3.1 and 3.2 enough, or does it need a practice sheet?
4. Is 6 Dec really free, and is there any known closure (semester end, trips, exams in other subjects)?

## 6. Material to build (not done yet)

| Item | For meeting | Status |
|---|---|---|
| Trimmed decks and briefs for 4.4, 5.1–5.2, 7.1–7.2, functions (no Turtle, no `not`) | P4–P9 | 4.3 built; rest not built |
| Quizzes Q2, Q3 (Q1 exists) | P5, P9 | Not built |
| Tests T1 and T2 with keys | P6, P10 | Not built |
| Mixed labs and gap-closing stations | P6, P10, P11 | Not built |
| Mock exam in mafmar format (if the past exams are unsuitable) and keys | P12, P13 | Not built |
| Update `course-map.md` and `class-progress.md` to this order | — | Done 18 Nov, revised 20 Nov (3.2→22 Nov), 30 Dec (P3-onward re-plan) |
