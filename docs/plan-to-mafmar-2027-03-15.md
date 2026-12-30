# Plan to the mafmar exam — Python A, Monday 15 March 2027

Source of scope: [`ministry-source/focus-python-a-tashpaz-he.pdf`](ministry-source/focus-python-a-tashpaz-he.pdf) (the תשפ"ז focus document). Course status: [`../class-progress.md`](../class-progress.md), [`../course-map.md`](../course-map.md).
Status: **approved by the teacher on 18 Nov 2026; P4 onward re-planned 30 Dec 2026, then corrected again 30 Dec 2026** after 4.1/4.2 split into two meetings. The 27 Dec meeting was first thought lost; the teacher has since corrected this — see below. Applies to Grade 7 and Grade 8 (same point in the course).

> **Correction, 30 Dec 2026 (later the same day):** the teacher has confirmed Turtle combined with conditions/loops/algorithms **will** be on the mafmar exam, contrary to the "excluded" column below (which is not updated — it reflects how the focus document was read before this correction). No lesson was changed because of this: 4.4, 5.1/5.2, 7.1/7.2 and the P9 functions addendum stay Turtle-free, same as before. Instead, Turtle-combined practice was added to the pre-exam review meetings only — P10's mixed lab, the T2/R1/R2 tests, and P11's gap-closing stub. See `../course-map.md`'s coverage-gap table and `../units/u5-loops/teacher/` (P10/R1/R2 files) for what was actually added.

> **Correction, 30 Dec 2026 (a third correction, same day):** **27 Dec was not actually lost** — the teacher taught 4.3 `if`/`if/else` that day, and the class now moves on to 4.4 next (Sun 3 Jan 2027). This recovers the slot the P4-onward re-plan above had treated as a loss, so **P4 onward now shifts one week earlier** (table in §3 updated below). This also frees up **14 Mar** as a genuinely open Sunday right before the exam, with no content assigned yet — e.g. restoring a rehearsal to a full 90-minute simulation, or an extra review day, both still open decisions for the teacher (see §4 and §5).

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

Sundays from 22 Nov to 14 Mar, skipping only 6 Dec (Hanukkah): **16 meetings**. 27 Dec was taught after all (4.3), so nothing is actually skipped there. The 14 Mar meeting is now a free Sunday the day before the exam (see the correction above).
3.2 was **not** taught on 15 Nov (teacher's correction, 18 Nov): it moved to 22 Nov with the Q1 quiz lab moving again to 29 Nov, using the one flex slot. 4.1/4.2 then took two meetings instead of the one planned here — one unbudgeted loss, absorbed by shifting every meeting from P4 onward one week earlier (27 Dec's slot, originally thought lost too, turned out not to be). Exam length and room are still not confirmed.

## 3. The plan

Phases: **A** teach exam material (P1–P6) · **B** full-scope tests and gap closing (P7–P9) · **C** exam rehearsal and final preparation (P10–P13).

Rows up to P3 are as actually taught (`class-progress.md`); P4 onward is the 30 Dec 2026 re-plan, shifted one week earlier the same day once 27 Dec turned out not to be lost.

| # | Sunday | Content | Assessment / practice |
|---:|---|---|---|
| P1 | 22 Nov ✅ | 3.2 Input/Output & Arithmetic, first teaching of `input()` (lecture only; lab/quiz slipped to P1b) | — |
| P1b | 29 Nov ✅ | Unit 3 review + lab | **Quiz Q1** (variables) |
| P2 | 13 Dec ✅ | 4.1 Boolean expressions — comparisons | Trace-table warm-up |
| P2b | 20 Dec ✅ | 4.2 Boolean expressions — `and`/`or`/`not` (connectives) | Exit ticket |
| P3 | 27 Dec ✅ | 4.3 `if`, `if/else` | Written exit ticket |
| P4 | 3 Jan | 4.4 compound conditions, nesting, `elif`; Turtle part cut (not examined) | Trace-table warm-up |
| P5 | 10 Jan | 5.1 `for` and `range`, loop variable, running total, **with 5.2's range-with-a-step folded in as a short extension** | **Quiz Q2** (15 min, Unit 4) |
| P6 | 17 Jan | Mixed lab: ch. 3, 4, 5 together (45 min) | **Test T1** (45 min, Units 3–5) |
| P7 | 24 Jan | T1 feedback (15 min) + 7.1 counter | Exit ticket |
| P8 | 31 Jan | 7.2 accumulator, average, minimum and maximum | Trace-table warm-up |
| P9 | 7 Feb | Functions in exam scope: structure, call, no parameters, no return, naming and documentation (8.2 trimmed) | **Quiz Q3** (15 min, Unit 7) |
| P10 | 14 Feb | Mixed lab across all examined chapters | **Test T2** (60 min, all examined chapters, mafmar format) |
| P11 | 21 Feb | T2 feedback and gap closing by weak topic (the former flex slot, reused again) | Short retake quizzes by topic |
| P12 | 28 Feb | — | **Rehearsal R1**: half-exam under conditions (45 min) + immediate review (45 min) |
| P13 | 7 Mar | R2 rehearsal + its own review, same meeting. **No new material.** (Aids sheet/logistics/Q&A moved to 14 Mar below, decided 30 Dec 2026, so this meeting stays just the rehearsal + review.) | **Rehearsal R2**: half-exam under conditions (45 min) |
| — | 14 Mar | **Final review & logistics meeting** (decided 30 Dec 2026, using the slot recovered from 27 Dec): aids sheet (דף עזר, built 30 Dec 2026), exam-day logistics, quick-fire per-chapter Q&A. No new material. **Logistics/Q&A content not yet built.** | — |

Totals: 9 meetings of new material before 15 Mar (3.2, 4.3, 4.4, 5.1+5.2, 7.1, 7.2, functions — 4.3 now counted as taught, not re-taught), 2 tests (T1, T2), 3 quizzes (Q1–Q3), 2 half-length rehearsals (each paired with its own review in the same meeting), 1 gap-closing meeting, plus 1 free Sunday (14 Mar) not yet assigned.

**Trade-off:** both rehearsals are still 45-minute half-exams instead of full 90-minute simulations, each immediately followed by review rather than reviewed the following week — this was set when 27 Dec was still thought lost. **Decided 30 Dec 2026:** rather than rebuild the already-built R1/R2 mock materials to full length, the recovered 14 Mar slot is spent decompressing P13 instead — moving its aids-sheet/logistics/Q&A content to its own dedicated final meeting. **Confirmed 30 Dec 2026 (same day, review follow-up):** the real exam is 90 minutes with an open syntax reference sheet (דף עזר) permitted — the teacher explicitly chose to keep this order (sheet introduced 14 Mar, after both 45-minute rehearsals) rather than move the sheet earlier so a rehearsal could use it. Neither rehearsal simulates full exam length or uses the aids sheet; this is accepted, not an open question.

## 4. Rules of the plan

- **Exam-first order:** nothing out of scope is taught before 15 Mar. Meetings 5.3, 5.4, 6.1–6.4, 7.3, 8.1, 8.3, 8.4 and 9.1–9.6 (16 meetings) move to **after the exam**, from 21 Mar. The school year then has about 11–14 Sundays for them, so merging will be needed. That is a later decision.
- **Trim, don't extend:** 5.1–5.2 and 8.2 are compressed to exam scope. Official unit minutes (Unit 5: 360, Unit 8: 360) are not met before the exam; the remainder is taught afterwards.
- **If a Sunday is lost:** the flex slot has been used twice so far — once when 3.2 moved to 22 Nov, and again when 4.1/4.2 took two meetings instead of one (absorbed by shifting P4 onward one week earlier once 27 Dec turned out not to be lost after all). **14 Mar is now spent** (final review/logistics meeting, decided 30 Dec 2026 — see §3); a further lost Sunday would mean cutting a quiz or the gap-closing meeting (P11).
- **Past exams:** use only items inside the focus. The index of past exams is in [`ministry-source/exam-index-python-a-he.pdf`](ministry-source/exam-index-python-a-he.pdf) (links only, so the teacher must download them). Older exams can include `while`, strings or functions with parameters; mark or replace those items before use. Check the aids sheet (דף עזר) of the relevant year.
- **Pass line before rehearsal:** T2 average and a per-chapter table decide what P12 covers.

## 5. Open questions

1. Exam length and the exact format (parts, points) are not in the repo: confirm from the Ministry's circular or the exam index.
2. Are Turtle loops within "basic Turtle commands" in chapter 2? The focus excludes Turtle in chapters 3, 4, 5 and 7 but chapter 2 allows basic commands. I plan to keep Turtle to the Unit 2 commands only.
3. Is the `% `-and-`//` content in 3.1 and 3.2 enough, or does it need a practice sheet?
4. Is 6 Dec really free, and is there any known closure (semester end, trips, exams in other subjects)?

## 6. Material to build

Status as of 30 Dec 2026 (the "materials pass" built decks/labs/homework/keys for every P4–P13 meeting the same day; see `class-progress.md`'s "Materials pass, 30 Dec 2026" entry) — this table was last current on 29 Dec and is kept for history, not as the live status; `course-map.md`'s per-row ✅/❌ marks are the live source.

| Item | For meeting | Status |
|---|---|---|
| Trimmed decks and briefs for 4.4, 5.1–5.2, 7.1–7.2, functions (no Turtle, no `not`) | P4–P9 | ✅ Built 30 Dec 2026, not yet teacher-reviewed |
| Quizzes Q2, Q3 (Q1 exists) | P5, P9 | ✅ Built 30 Dec 2026 |
| Tests T1 and T2 with keys | P6, P10 | ✅ Built 30 Dec 2026 |
| Mixed labs and gap-closing stations | P6, P10, P11 | ✅ Built 30 Dec 2026 (P11 mostly stub, fillable only after T2 is graded) |
| Mock exam in mafmar format (if the past exams are unsuitable) and keys | P12, P13 | ✅ Built 30 Dec 2026 (no usable past exam found; built as a mock) |
| Final review & logistics materials (aids sheet, Q&A, quick-fire per-chapter review) | 14 Mar | ✅ Aids sheet built 30 Dec 2026 (`units/u5-loops/assessment/exam-aids-sheet-he.html`); exam-day logistics and the per-chapter Q&A content are still not written |
| Update `course-map.md` and `class-progress.md` to this order | — | Done 18 Nov, revised 20 Nov (3.2→22 Nov), 30 Dec (P4-onward re-plan), 30 Dec (27 Dec/4.3 correction + one-week shift), 30 Dec (14 Mar decision + post-exam calendar/mapping draft), 30 Dec (materials pass, review follow-up) |
