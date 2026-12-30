# Changes after the 30 Dec 2026 course/content review

Source: [`REVIEW-REPORT.md`](REVIEW-REPORT.md) — an external review of the repo at commit `3a2f0ce` (the state just before this session's 16-lesson post-exam materials build), covering §5 lesson-by-lesson findings and §10's prioritized backlog (A01–A13). The review itself splits into self-contained technical corrections and real scope/policy decisions it explicitly defers to the teacher. Only the former were executed here; the latter are listed as "not changed" below for the teacher to decide.

Commit: `51122ab`.

| # | Finding (review §5/§10) | Change | Files |
|---|---|---|---|
| 1 | P4 slide 10: nesting framed as the only way to handle per-failure messages | Reworded takeaway: nesting is a convenient representation when the inner decision depends on the outer succeeding, not a requirement; `if`/`elif` can also distinguish failures | `L04-compound-conditions/slides-draft-he.html` |
| 2 | P4 slide 14: three separate `if`s' claimed output (2 lines) ignores the third "always true" `if` | Made the third `if` explicit (`if True:`) and corrected the answer to 3 lines | same file |
| 3 | P4 slide 15: `else` binds "to the nearest `if`" could be read as nearest in the text, not nearest at the same indentation | Heading now says "nearest `if` at the same indentation" | same file |
| 4 | P4 slide 16: "the program stops there" conflates branch exit with program termination | Replaced with "this branch ends; execution continues after the whole `if`/`elif`/`else`" | same file |
| 5 | P4 lab key: max-of-three claims `>=` is required or nothing prints on a 3-way tie | Corrected — `>` also works; the closing `else` always catches the tied case and prints a correct (tied) value. `>=` vs `>` only changes *which* variable is reported, not whether anything prints | `L04-compound-conditions-lab-key-he.md` |
| 6 | P4 lab key: invalid-age `and`/`or` mistake description was backwards | Fixed: using `and` makes the filter condition impossible, so **no** age (valid or invalid) is ever flagged `Invalid age` — not "every valid age" | same file |
| 7 | P4 lab key: shape/size domain and boundary values not spelled out | Added explicit size boundary tests (19/20/200/201) and the shape domain note (any string not `"square"`/`"triangle"` falls to `else`) | same file |
| 8 | 4.1/4.2 lab filename collision: both save as `G7_U4_M1_Booleans_<Name>.py` | L02 now saves as `G7_U4_M1_Connectives_<Name>.py` (kept M1 — matches the Ministry module split across two meetings — only the topic suffix changed) | `L02-connectives.md` (source) + rebuilt `L02-connectives.html` |
| 9 | P5 (5.1) slide 14: "stop is the last value in parentheses," on a slide whose own examples all carry a step argument after it | Reworded: stop is the second argument, not necessarily the last value in parentheses | `L01-for-loops/slides-draft-he.html` |
| 10 | P5 (5.2) lab Q2: claims `range(n, -1, -2)` always reaches 0; false for odd `n` (e.g. `n=7` → 7,5,3,1) | Constrained the question to even, non-negative `n`; added an `n=0` test case; teacher key gets a note explaining the parity pitfall so it isn't mistaken for a real bug if a student tries odd `n` | `L02-range-with-step-lab-he.docx`, `L02-range-with-step-lab-key-he.md` |
| 11 | T1 key Q3: question asks only for printed output, but the key scores "computation" and "final value" as separate points | Rescored: both points per line are for the correct final output; no working required | `t1-test-key-he.md` |
| 12 | T1 key Q4: printed header says 4 points, key awards 1+1+1=3 | Rescored 1+1+2 (part ג׳ doubled — it requires building one combined expression, not reusing part א׳'s result) — now reconciles with the header | same file |
| 13 | U2.1 slide: "to finish in the same direction, the sum of turns is 360°" stated as a general rule | Scoped to "in one full circuit around a shape like the square or triangle we drew" | `L01-first-moves/slides-draft-he.html` |
| 14 | U2.2 `warm_up()`/`dashed_road()`: defined but never called, yet the slide asks what they draw | Added the call in each codebox | `L02-pen-appearance-and-stamps/slides-draft-he.html` |
| 15 | U2.2 dashed-road trace: deleting the second `pendown()` claimed only 1 dash survives | Corrected to 2 — the first two dashes are drawn before the deleted line is ever reached; only the third is lost | same file |
| 16 | U3: quiz and deck notes (22/29 Nov, already taught and graded) teach `char` as a real separate Python type | Added a dated teacher-only note that Python has no `char` type (a character is a length-1 `str`) without touching the historical quiz/deck content or any recorded grade | `quiz-5q-nov29-key-he.md`, `L02-consolidation-deck-notes-he.md` |

## The 6 deferred decisions — resolved by the teacher, 30 Dec 2026 (same day)

- **`not` in Q2/T1/T2/R1/R2:** **kept scored as-is.** No change.
- **Turtle vs. the focus PDF's exclusions:** **checked, not changed.** T2 Q12 (`for`/`range`), R1 Q10 (`if`/`elif`/`else`/`and`), R2 Q10 (no-parameter functions) — none combine Turtle with an actually-excluded construct (`not`, `while`, nested loops, strings, random, params/global, events). See `course-map.md`'s exam-scope bullet.
- **Official exam duration/format/permitted aids:** **confirmed — 90 minutes, open syntax reference sheet (דף עזר) permitted.** The sheet is now built: [`units/u5-loops/assessment/exam-aids-sheet-he.html`](../../../units/u5-loops/assessment/exam-aids-sheet-he.html), scoped to the taught pre-exam material only. The teacher chose to keep its first use at the 14 Mar meeting (**kept current order**, not moved earlier) even though that means neither R1 nor R2 rehearses with it.
- **Whether 20 Jun 2027 is a real teaching day:** **likely lost.** The post-exam mapping shrank from 12 to 11 Sundays: 9.6 (final checkpoint, a review/game activity) now merges into 13 Jun with 9.5 instead of standing alone on the dropped 20 Jun — the only new merge, low risk since 9.6 isn't new instructional content. Done the same day; see `course-map.md`'s post-exam mapping table.
- **Relabeling all 33 built labs/homework** into core/extra/challenge tiers: **declined — kept as-is**, all questions stay equally mandatory.
- **Rewriting P4–P13 teacher-notes time budgets** to the review's proposed splits: **declined — the already-built mapping (committed in `aff12fc`) stands.**

## Remaining A01–A13 backlog and §12 questions — reviewed one by one, 30 Dec 2026 (same day)

Went through every remaining A-item and both still-open §12 questions individually with the teacher (§12 Q3–Q6 were already resolved above). Outcome:

| Item | Ask | Outcome |
|---|---|---|
| A04 (remainder) | P5: assign exact required lab questions for the 75-min meeting; clarify `+=` shorthand-before-taught policy | **Declined** — left for the teacher to judge in the moment |
| A05 (remainder) | Q3 Q2/Q5 imply untaught iterable/list concepts (`for value in values`) | **Declined** — Q3 left as-is |
| A06 (remainder) | T1: more independent writing; replace the reused ticket-pricing problem | **Declined** — T1 left as-is |
| A08 | P7/P8/P9: map tasks to time, add boundary/negative tests, require actual function calls | **Declined** — left as built |
| A09 | Spread Turtle integration earlier than P10/P11; fix P10's 30/60 time-split arithmetic | **Declined** — left as built |
| A10 | T2 Q5/Q2 and R1/R2 Q9/Q10 scoring/rubric issues | **Declined** — left as built |
| A13 (remainder) | Older decks: actual coordinate coverage, installation-alternative currency | **Declined** — not checked |
| §12 Q1 | Was 4.3's lab actually completed independently on 27 Dec, both grades? | **Yes, completed independently** — P4's current recap level stands, no change |
| §12 Q2 | Was 2.4 (coordinates/exam notation) actually taught? OK to test it? | **Yes, taught; OK to test** — no existing material contradicts this, no change needed |

A07, A11 and A12 are covered above (doc-sync work throughout this session; the 11-Sunday/8.2 re-plan; visual QA stays impossible in this environment). A02's "required subset and challenge grading" clause and A09/A10's scope overlap the already-declined lab-relabeling decision.

A03/A01's acceptance criteria were already met by the Tier-1 fixes above. Nothing above is reopened without the teacher raising it again.
