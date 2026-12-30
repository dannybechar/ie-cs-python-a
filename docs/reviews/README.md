# External reviews

Records of lesson/course reviews by an outside reviewer (ChatGPT for the Unit 2 reviews below; source unspecified for the 2026-12-30 course-plan review), one folder per review.

| Review | Lessons | Files | Outcome |
|---|---|---|---|
| [`unit2-m1-m2/`](unit2-m1-m2) | Unit 2 Meetings 1–2 | [`REVIEW-REQUEST.md`](unit2-m1-m2/REVIEW-REQUEST.md) (brief sent to the reviewer), [`REVIEW-CHANGES-v2.md`](unit2-m1-m2/REVIEW-CHANGES-v2.md) (what changed per finding) | All findings applied before the lessons were added to [`units/u2-turtle-graphics`](../../units/u2-turtle-graphics) |
| [`unit2-test/`](unit2-test) | Unit 2 test, Forms A and B | [`REVIEW-REQUEST.md`](unit2-test/REVIEW-REQUEST.md) (brief sent to the reviewer), [`REVIEW-REPORT.md`](unit2-test/REVIEW-REPORT.md) (reviewer's report), [`REVIEW-FOLLOWUP.md`](unit2-test/REVIEW-FOLLOWUP.md) (what was accepted, rejected and left open) | Valid findings applied (8 fixes). One reported key error was a false positive; open items left to the teacher |
| [`unit2-written-test/`](unit2-written-test) | Unit 2 written turtle test, Form A (time estimate) | [`REVIEW-FOLLOWUP.md`](unit2-written-test/REVIEW-FOLLOWUP.md) (findings and decisions; the request and report were chat-only) | Time and grid findings applied in revision 2; one reported grid error was a false positive; pilot timing left open |
| [`python-a-course-plan-2026-12-30/`](python-a-course-plan-2026-12-30) | Whole course to date: U0–U3, P4–P13, Q2/T1/T2/R1/R2, the post-exam plan | [`REVIEW-REPORT.md`](python-a-course-plan-2026-12-30/REVIEW-REPORT.md) (full review, request was outside this repo), [`REVIEW-CHANGES.md`](python-a-course-plan-2026-12-30/REVIEW-CHANGES.md) (what changed per finding) | 16 self-contained technical fixes applied (P4/P5 decks and keys, the 4.1/4.2 filename collision, T1 key rubric, U2/U3 wording). Scope/policy items (exam `not`-scoring, Turtle-approach clarification, the lab mandatory-vs-core relabeling, post-exam time-split) left open for the teacher |

The review requests list file names as they were in the review folder, e.g. `m1-lesson-notes.md`. Since the 2026-11-14 restructure the current versions are in the unit's folder under `units/` with new names (the lab brief is `lessons/L<NN>-<slug>.md`, the lesson notes are `teacher/L<NN>-<slug>-notes.md`); the old-to-new map is in [`units/README.md`](../../units/README.md#files-before-and-after-the-restructure).

For `unit2-test/`, the files the reviewer saw (`Version_A_student_test.md` and the like) were plain-text exports of the question data in [`tools/unit-test-builder/`](../../tools/unit-test-builder/README.md) and are not committed. The tests themselves are in [`units/u2-turtle-graphics`](../../units/u2-turtle-graphics/README.md#unit-2-test).
