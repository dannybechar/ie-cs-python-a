# Changes after the full-year syllabus alignment audit, 30 Dec 2026

Source: [`REVIEW-REPORT.md`](REVIEW-REPORT.md) — a second external audit of the repo, read-only, dated the same day as and superseding the annual-coverage assumptions of the earlier [course-plan review](../python-a-course-plan-2026-12-30/REVIEW-REPORT.md). Its core claim: the year-end school test covers the *entire* syllabus, not just March's focus scope, so a March exclusion is not an annual exclusion.

Commits: `314b19c` (Tier-1 technical fixes), `1f84b11` (year-end exam slot), `a4e9a23` (G3/G6/G7/G8 required-task additions).

## Tier 1 — technical bugs in already-built post-March material (§4.2), all fixed and verified

| Finding | Fix |
|---|---|
| 5.4 slide: "runs = outer × inner" stated as universal | Scoped to "when the inner range is fixed" — the lab's own stairs/triangle questions use a variable inner range |
| 5.4 slide: `scores[student]` references an undefined collection | Switched to `int(input(...))` per iteration |
| 5.3 slide: update-in-body overclaimed to guarantee termination | Added that a human-input validity loop still depends on the user eventually typing a valid value — the program can't force that |
| 6.4 lab/HW Q3: no length check despite the prompt requiring an exact length | Added `len(code) == 6` / `len(code) == 5`, plus a wrong-length test case, to the docx and the key |
| 9.5 lab Q4 key: `start_motion()` could start a second timer chain on rapid stop/restart | Rebuilt as one permanent chain that always reschedules and only toggles whether it moves |
| 9.5 HW Q2 key: `dx=8` against boundaries 300/-100 overshoots to 304 | Changed to `dx=10` (divides both boundaries exactly) with `>=`/`<=` |
| 9.6 lab Q3/Q4/Q5, HW Q1/Q2/Q3 keys: first timer tick fired immediately, finishing every countdown one interval early | Deferred the first call through `ontimer` in all six |
| 9.6 lab Q5: "20 pixels or less" vs. code's strict `< 20` | Reworded to "less than 20 pixels" to match the code |
| All 12 unit 9 docx files: ambiguous "same file for all questions" instruction, risky with `turtle.done()`/listeners/timers | Added an explicit instruction to clear the previous question's code before running the next |

## Tier 2 — teacher decisions, 30 Dec 2026 (same day)

- **Year-end exam slot:** reserved **13 Jun**. 9.6 (the capstone game) moved to **6 Jun**, joining 9.3+9.4 as a **triple merge** — confirmed by the teacher despite the time risk (~30 min per lesson instead of 90). 13 Jun becomes 9.5 + the reserved exam slot. See `course-map.md`'s post-exam mapping table.
- **Return-lite scoring:** **teach only, don't score.** 8.3's return-value practice stays for learning; the year-end test's Functions section covers only the official non-returning-function requirement.
- **Delivery-evidence check** (4.2's truth-table reverse task, 2.4's coordinates/object bridge, 3.1's variable-driven square): **not sure, needs to be checked** — left open, not assumed either way.
- **G1 (`math` library addendum):** declined.
- **G2 (`isnumeric` alongside `isdigit`):** declined.
- **G3 (`turtle.write` promoted to required):** **done.** 6.4 lab Q5 is now a required 10-point question (100 total), redesigned to write a *computed* string (`input` → `upper()` → `write`) instead of the constant `"Done"`.
- **G4 (required Turtle+constructs tasks for 3.1/conditions/while/nested-loops):** declined.
- **G5 (truth-table reverse-direction question):** declined.
- **G6 (unlabeled pattern-selection + correctness-explanation questions):** **done.** Added one such question to each of 5.3, 5.4 and 7.3's "write in your notebook" exit checks.
- **G7 (explicit 8.2 stand-in):** **done.** 8.1 lab Q5 (`draw_triangle`/`spin_triangle`) is now documented as the official required coverage item for 8.2's dropped content, not left implicit.
- **G8 (Screen()/Turtle() creation diagnostic):** **done.** Built `units/u2-turtle-graphics/teacher/object-style-diagnostic-he.md`, wired into P11's existing Turtle station.
- **G9 (protect all four event families from the new test's time pressure):** **already covered** — nothing in 9.1–9.6 was trimmed by the schedule change; confirmed, no action needed.
- **G10 (build the year-end exam's actual content/blueprint, §6):** **deferred — "we will deal with it closer to the date."** The slot is reserved; the exam itself (format, duration, question bank) is not built.

## Not actioned

- The audit's §7 "annual coverage register" (a new tracking file/columns beyond `course-map.md`) — not requested, not built.
- Visual/print QA of the Hebrew DOCX files in real Word/LibreOffice — not possible in this environment (same standing limitation as the first review).
