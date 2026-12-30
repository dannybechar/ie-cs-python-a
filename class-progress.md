# Class progress — Grade 7 and Grade 8, Python A

Where each class is in the course. Updated by the teacher's say-so after each lesson; planned order and target weeks are in [`course-map.md`](course-map.md).

Status: ✅ taught · ▶ next · ⏳ planned. The two classes are at the same point.

## Where we are (30 Dec 2026)

- **Exam:** the mafmar Python A exam is **Monday 15 Mar 2027**. Approved dated plan: [`docs/plan-to-mafmar-2027-03-15.md`](docs/plan-to-mafmar-2027-03-15.md); scope: [`docs/ministry-source/focus-python-a-tashpaz-he.pdf`](docs/ministry-source/focus-python-a-tashpaz-he.pdf). Exam-first order: Units 6 and 9, most of 8, and 5.3, 5.4, 7.3 move to after the exam.
- **Done (both grades, identical):** Unit 0, Unit 1, **Unit 2 including its written test**, **Unit 3 in full**: 3.1 (Sun 8 Nov, pre-alignment version), 3.2 lecture (Sun 22 Nov: `input()`/output, `* / - + // %`, types bool/int/float/char/string), and the Unit 3 review + lab + **Q1 quiz** (Sun 29 Nov, P1b), **4.1 Boolean expressions — comparisons** (Sun 13 Dec, P2), and **4.2 Boolean expressions — `and`/`or`/`not` (connectives)** (Sun 20 Dec, P2b). **`input()` was NOT taught in 3.1** (teacher, 20 Nov); first taught in 3.2.
- **Correction, 30 Dec 2026 (later the same day):** **27 Dec was not lost after all** — the teacher taught **4.3 `if`, `if/else`** that day (both grades). The frontal lesson had been adapted for no computer lab (every task read "predict what this program will print for ..." instead of "write code that..."; the separate lab worksheet, with computer access, needed no such adaptation). This recovers the slot the P4-onward re-plan below had treated as a loss, so **every P4–P13 date in the table moves one week earlier** (plan IDs unchanged), and **14 Mar 2027** is now a free Sunday right before the exam with no content assigned yet.
- **Next, Sun 3 Jan 2027 (P4):** **4.4 compound conditions, nesting, `elif`** (no Turtle part, not examined). Materials: see [`units/u4-conditional-execution/README.md`](units/u4-conditional-execution/README.md).
- **P4 onward re-planned 30 Dec 2026, then shifted a week earlier the same day** (detail: [`docs/plan-to-mafmar-2027-03-15.md`](docs/plan-to-mafmar-2027-03-15.md) §2–4): the flex slot has been used twice (3.2's move, the 4.1/4.2 split); 5.2's range-with-a-step is still folded into the 5.1 meeting (P5), and both exam rehearsals are still shortened to a 45-minute half-exam immediately followed by review in the same meeting (P12, P13) — now with slack again from the recovered 27 Dec slot, this format is **not re-decided yet**; the newly free 14 Mar could restore one rehearsal to full length instead. **Then:** 4.4 (Jan 3), 5.1+5.2 (Jan 10), T1 (Jan 17), 7.1–7.2 and exam-scope functions, per the table below. Decks for Unit 4 onward still show pre-alignment content and need trimming ([`docs/ministry-program/deck-sheet-backlog.md`](docs/ministry-program/deck-sheet-backlog.md)).
- **Materials pass, 30 Dec 2026:** every one of the 17 pre-exam lessons (0.1 through the P9/8.0 addendum) now has an in-class presentation deck (`lessons/L<NN>-<slug>/slides-draft-he.html`, not yet teacher-reviewed) and a 5-question lab + 3-question homework worksheet with teacher keys — new everywhere except 4.1, 4.2, 4.3, 4.4 and 7.1, whose previously-approved labs (4-6 questions) were **replaced** with new 5-question versions and are therefore unreviewed again too. All linked from `CONTENTS.md` and each unit's `README.md`. Everything was also exported into per-lesson date folders (`YYYYMMDD`) under `~/Downloads/2027_IE_ME/python-a/` for the teacher to pull from directly.
- **Post-exam materials pass, 30 Dec 2026:** the 14 Mar meeting is decided (final review & logistics, see the table below), and the 12-Sunday post-exam calendar was corrected against the actual Ministry calendar (Passover is 13–28 Apr, not 11–25; 27 Jun is already inside summer break). The teacher approved the resulting 16-meeting → 12-Sunday mapping (4 flagged merges) the same day, and all 16 post-exam lessons (5.3, 5.4, 6.1–6.4, 7.3, 8.1, 8.3, 8.4, 9.1–9.6) now have a deck, 5Q lab, 3Q homework and teacher keys built to the same standard — not yet teacher-reviewed. See `course-map.md`'s post-exam mapping table for per-meeting detail. **Corrected the same day** (see the review-follow-up bullet below): 20 Jun turned out not to be a real teaching day, so this is now **11** Sundays and **5** merges, not 12 and 4; and the **Unit 8.2 gap** is resolved, not open — the teacher decided its Turtle-specific content doesn't need a post-exam slot.
- **External course/content review executed, 30 Dec 2026:** an outside review of the whole course (U0–U3, P4–P13, Q2/T1/T2/R1/R2, the post-exam plan) produced 16 self-contained technical fixes, now applied — P4/P5 deck wording, the P4 lab key's max-of-three/invalid-age/boundary-test errors, the 4.1/4.2 lab filename collision, the P5 Q2 odd-`n` bug, T1's Q3/Q4 rubric mismatches, and a few U2/U3 wording fixes (U3's were added as dated teacher-only notes, not changes to the already-taught/graded 22/29 Nov quiz). Full findings and per-item disposition: [`docs/reviews/python-a-course-plan-2026-12-30/`](docs/reviews/python-a-course-plan-2026-12-30/REVIEW-CHANGES.md).
- **Review's 6 deferred decisions made, 30 Dec 2026 (same day):** (1) `not` stays scored on the mocks, as-is; (2) Turtle question combinations checked against the focus PDF's exclusions — all three (T2 Q12, R1 Q10, R2 Q10) are clean, no change needed; (3) the real exam is confirmed **90 minutes with an open syntax reference sheet (דף עזר) permitted** — the sheet is now built ([`units/u5-loops/assessment/exam-aids-sheet-he.html`](units/u5-loops/assessment/exam-aids-sheet-he.html)), and the teacher chose to keep its first use at the 14 Mar meeting rather than move it earlier so a rehearsal could use it; (4) **20 Jun 2027 is likely lost**, not a normal teaching day — the post-exam mapping shrank from 12 to **11** Sundays, re-done the same day: 9.6 now merges into 13 Jun with 9.5 instead of standing alone on the dropped 20 Jun; (5) lab/homework question labeling stays as-is (no core/extra/challenge tiers); (6) the already-built post-exam time-split stands over the review's alternative proposal. **Superseded, 30 Dec 2026 (full-year syllabus audit follow-up, same day):** item (4)'s "9.6 merges into 13 Jun with 9.5" is stale — the year-end cumulative exam needed a slot, so 9.6 moved again, to 6 Jun (making it a triple merge with 9.3+9.4), freeing 13 Jun for 9.5 + the year-end test. See `course-map.md`.
- **Full-year syllabus alignment audit executed, 30 Dec 2026 (same day):** a second outside audit, checking the whole course against the official 49-objective Ministry curriculum for the entire year, not just March's focus scope. Found 9 technical bugs in already-built post-March material (all fixed) and 10 flagged gaps (G1–G10) in required-but-not-secured content. The teacher: reserved **13 Jun** for the year-end cumulative exam (moving 9.6 to a 6 Jun triple merge with 9.3+9.4); decided return-lite is taught but not scored on that exam; approved 4 of the 10 gaps (G3 `turtle.write` promoted to required, G6 unlabeled pattern/correctness questions added, G7 designated 8.1 Q5 as the 8.2 stand-in, G8 a new Screen()/Turtle() diagnostic built for P11); declined the rest; and deferred building the exam's actual content/blueprint to closer to the date. Full findings and disposition: [`docs/reviews/python-a-full-syllabus-alignment-2026-12-30/`](docs/reviews/python-a-full-syllabus-alignment-2026-12-30/REVIEW-CHANGES.md).

## Progress table

Teaching order from [`docs/plan-to-mafmar-2027-03-15.md`](docs/plan-to-mafmar-2027-03-15.md); dates are the planned Sundays. Status: ✅ done · ▶ next · ⏳ planned. Both classes are at the same point and follow the same schedule.

| Plan | Date | Meeting / assessment | Grade 7 | Grade 8 | Notes |
|---|---|---|:---:|:---:|---|
| — | Oct 4 | 0.1 Environment Setup | ✅ | ✅ | |
| — | Oct 11 | 1.1 Introduction to Python | ✅ | ✅ | |
| — | Oct 18 – Nov 1 | 2.1, 2.2, 2.3 Turtle & Graphics | ✅ | ✅ | |
| — | Oct 29 / Nov 6 | **Unit 2 written test** | ✅ Form B | ✅ Form A | Grade 8 mean 94.6, Grade 7 mean 90 (range 65–100); details in [`tools/unit-test-builder/README.md`](tools/unit-test-builder/README.md) |
| — | Nov 8 | 3.1 Variables, Input/Output & Arithmetic | ✅ | ✅ | Pre-alignment version. Lab sheet: [`lab-sheet-he.pdf`](units/u3-variables-io-arithmetic/lessons/L01-variables-io/lab-sheet-he.pdf) |
| P1 | Nov 22 | 3.2 Input/Output & Arithmetic (lecture part) | ✅ | ✅ | `input()`, `* / - + // %`, types bool/int/float/char/string taught. Lab and Q1 quiz NOT done (24 Nov report) |
| P1b | Nov 29 | Unit 3 review, lab, **Q1 quiz** (inside the lab) | ✅ | ✅ | Added 24 Nov; lab sheet [`lab-sheet-he.pdf`](units/u3-variables-io-arithmetic/lessons/L02-from-input-to-result/lab-sheet-he.pdf); quiz in [`assessment/`](units/u3-variables-io-arithmetic/assessment) |
| P2 | ~~Nov 29~~ Dec 13 | 4.1 Boolean expressions — comparisons | ✅ | ✅ | Moved a week (24 Nov); only 4.1 was covered — 4.2 did not fit and moved to P2b |
| P2b | Dec 20 | 4.2 Boolean expressions — `and`/`or`/`not` (connectives) | ✅ | ✅ | Added 19 Dec, split off from P2 |
| P3 | Dec 27 | 4.3 `if`, `if/else` | ✅ | ✅ | **Corrected 30 Dec: this meeting happened as planned, not lost** — both grades taught |
| P4 | Jan 3 | 4.4 compound conditions, `elif` | ▶ | ▶ | Built 30 Dec: Turtle task replaced, lab+key added; no `not`. Date moved a week earlier (27 Dec recovered) |
| P5 | Jan 10 | 5.1 `for`/`range` + **5.2 range-with-a-step folded in** + **Q2 quiz** (Unit 4) | ⏳ | ⏳ | Built 30 Dec: lesson retimed, countdown task added, Q2 quiz+key written |
| P6 | Jan 17 | Mixed lab + **T1 test** (Units 3–5, 45 min) | ⏳ | ⏳ | Built 30 Dec: review lab + T1 test + key written |
| P7 | Jan 24 | T1 feedback + 7.1 counter | ⏳ | ⏳ | Built 30 Dec: Task 3 dropped (Unit 6 dependency), lab+key added |
| P8 | Jan 31 | 7.2 accumulator, average, min/max | ⏳ | ⏳ | Built 30 Dec: donations task rebuilt without `while` (Unit 5.3 dependency) |
| P9 | Feb 7 | **Q3 quiz** (Unit 7) + functions in exam scope (new addendum lesson) | ⏳ | ⏳ | Built 30 Dec: new L00 addendum lesson (no while/Turtle/8.2 edits), Q3 quiz+key written |
| P10 | Feb 14 | Mixed lab (3 stations incl. Turtle) + **T2 test** (all chapters incl. Turtle, 60 min) | ⏳ | ⏳ | Built 30 Dec: mock T2 (no usable past exam found) + lab + key written; Turtle question added same day (confirmed examined) |
| P11 | Feb 21 | T2 feedback, gap closing (former flex slot, reused again) + fixed Turtle station | ⏳ | ⏳ | Stubbed 30 Dec: structure only, fill in after T2 is graded, except the Turtle station (fixed, not T2-contingent) |
| P12 | Feb 28 | **R1** half-exam rehearsal (45 min, incl. Turtle) + immediate review, same meeting | ⏳ | ⏳ | Built 30 Dec: mock half-exam (10 Q, 51 pts incl. Turtle) + key + review plan |
| P13 | Mar 7 | **R2** half-exam rehearsal (45 min, incl. Turtle) + its own review, same meeting; no new material | ⏳ | ⏳ | Built 30 Dec: mock half-exam (10 Q, 53 pts incl. Turtle) + key; aids sheet/logistics moved out to 14 Mar (decided 30 Dec) |
| — | Mar 14 | **Final review & logistics meeting** (decided 30 Dec, using the slot recovered from 27 Dec): aids sheet, exam-day logistics, quick-fire per-chapter Q&A — moved here from P13 | — | — | Aids sheet built 30 Dec (`units/u5-loops/assessment/exam-aids-sheet-he.html`); logistics/Q&A content not built yet |
| — | **Mar 15** | **Mafmar exam** | | | |
| after | Mar 21 – Jun 13 | 5.3, 5.4, 6.1–6.4 (merged), 7.3, 8.1+8.3 (merged), 8.4, 9.1+9.2 (merged), 9.3+9.4+9.6 (triple merge), 9.5 + year-end test — 11 confirmed Sundays, 5 flagged merges (one a triple) | ⏳ | ⏳ | Not examined on 15 Mar; mapping approved 30 Dec, re-mapped twice same day (20 Jun dropped then 9.6 moved to 6 Jun to free 13 Jun for the year-end test), all materials except the year-end test built 30 Dec, not yet taught/reviewed; see `course-map.md` |

## Exam coverage: done and still missing

Per the focus document. ✅ taught · ⏳ planned (plan ID) · — not on the exam. Update together with the table above.

| Ch. | Exam topic | Taught | Still missing | Assessed |
|---|---|:---:|---|---|
| 1 | Print (simple, compound), documentation, naming, file names | ✅ 1.1, 3.1 | | Q1 (P1b), T1, T2 |
| 1 | Function structure and call; no parameters, no return | ✅ intro in 1.1 | ⏳ P10 | Q3 (P10), T2 |
| 2 | Turtle library, window coordinates, basic commands | ✅ 2.1–2.3 | refresher ⏳ P12 | ✅ Unit 2 test |
| 3 | Variables, types, assignment | ✅ 3.1, 3.2 (types incl. char) | | Q1 (P1b) |
| 3 | `input`, input → calculation → output | ✅ 3.2 lecture (22 Nov), lab practice (29 Nov) | | T1 (P7) |
| 3 | Arithmetic operators, `%` and `//` | ✅ 3.1, 3.2, lab practice (29 Nov) | | Q1 (P1b) |
| 4 | Boolean conditions, `and`/`or` | ✅ 4.1 comparisons (13 Dec), 4.2 connectives (20 Dec) | | Q2 |
| 4 | `if`, `if/else`, compound conditions, `elif` | ✅ `if`/`if/else` (P3, 27 Dec) | ⏳ compound/`elif` P4 | Q2, T1 |
| 5 | `for` with a fixed count, `range` | | ⏳ P5, P6 | T1 |
| 7 | Counter | | ⏳ P8 | Q3 (P10) |
| 7 | Accumulator (sum, average, min/max) | | ⏳ P9 | Q3 (P10) |
| all | Whole exam, mafmar format | | ⏳ P11–P16 | T2, R1, R2 |
| 5.3, 5.4, 6, 7.3, 8 (rest), 9 | `while`, nested loops, strings, random, parameters, `global`, events | — | After the exam | — |

## How to update

After each lesson: change that row to ✅ for the class that had it, move ▶ to the next row, tick the topics in **Exam coverage**, and update **Where we are**. There is no flex slot left; if a Sunday is lost, see the note under the schedule in the course map and shift the dates here. Keep student names and grades out of this file (aggregates only).
