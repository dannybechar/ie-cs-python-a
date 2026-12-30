# Python-A — Course plan, teaching materials and assessment review

**Date:** 30 December 2026  
**Audience:** Danny Bechar and the course/deck/assessment authors  
**Perspective:** experienced middle-school computer science educator, teaching Python to first-time programmers in Grades 7–8  
**Review version:** GitHub `dannybechar/ie-cs-python-a`, `main`, commit [`3a2f0ce0e96dee7812b84ff05bf180c6db77bb26`](https://github.com/dannybechar/ie-cs-python-a/tree/3a2f0ce0e96dee7812b84ff05bf180c6db77bb26).

> **Scope and delivery limitation.** I could access the current repository through GitHub, but the physical directory `/home/danb/Downloads/2027_IE_ME/python-a` is not mounted in my execution environment. The repository's `class-progress.md` records exports to the dated lesson folders in that location; I cannot establish that those local copies are identical to the repository. This review therefore applies to the pinned repository snapshot. It should be saved in the requested local folder by the teacher after download. No course files or repository content were modified. This is a fresh course/content review, not a repeat of the earlier deck-skill review.

## 1. Executive assessment

**The course direction is good. The immediate risk is not an absence of material, but the gap between the ambitious material and demonstrable student mastery within the actual calendar.** The course has progressed from initial Turtle graphics and input/output to Boolean expressions and `if`/`else`. It now has substantial teaching decks, five-question labs, homework, answer keys and mock examinations. The use of Hebrew explanations, English Python code, concrete contexts and recurring predict/trace/write activities is appropriate. The teacher has correctly kept the national examination in view while retaining a broader annual curriculum.

The best recent change is the decision to use 14 March for a calm final preparation lesson rather than assume an additional new-content session. The separation between pre-exam core and post-exam enrichment is sensible, and the explicit recognition that Grade 7 and Grade 8 may have different actual progress is essential. Preserve those decisions.

However, I **would not yet release the entire pre-exam assessment sequence unchanged**. Five issues deserve attention before students receive the next materials:

1. **Timing and workload:** the new five-question lab standard has not been propagated to the lesson time budgets. A 90-minute middle-school session cannot simultaneously deliver all new slides, multiple full programs, feedback and a quiz. Define the mandatory in-class subset and optional tasks in each worksheet and teacher guide.
2. **Exam scope:** the official focus PDF explicitly excludes `not`, yet the two rehearsals, T2 and earlier internal assessments contain it. Keep it in the learning curriculum if desired, but exclude it from scores presented as national-exam predictions. Resolve the interpretation of the Turtle-integration exclusions with the teacher's confirmed scope decision.
3. **Independent programming practice:** students must be able to produce a short working program without a supplied template. Current tests emphasize output prediction and expression evaluation more heavily than extended program construction; a correct worksheet does not demonstrate independent code-writing fluency.
4. **Turtle transfer:** integrated Turtle conditions/loops/algorithms/functions have been confirmed as relevant by the teacher. They appear too late and too sparsely in the plan, and some assessment tasks mention Turtle without requiring actual Turtle reasoning. Distribute small, real transfer examples now rather than compress everything into P10/P11.
5. **Calendar and source synchronization:** several plans, notes, assessment keys and export inventories still reflect earlier dates or lesson contents. The post-exam schedule has 12 rather than 16 meetings, which removes 360 minutes. A compressed map must identify what is taught fully, taught in reduced scope, deferred or offered as an extension.

### Readiness summary

| Area | Assessment | Necessary action |
|---|---|---|
| Course design and progression | Strong foundation | Retain concrete examples and gradual shift to text programming |
| Next meeting (P4) | Ready after targeted corrections | Fix technical statements, set core lab tasks, check prior learning |
| Loops introduction (P5) | High timing risk | Reduce new concepts; correct `range` explanation; plan quiz separately |
| Algorithmic patterns (P7–P8) | Good content, crowded delivery | Establish a small mandatory practice set and test edge cases |
| No-parameter functions (P9) | Appropriate exam rescue | Require an independent definition and actual call, not merely reading |
| Test readiness and mock validity | Needs corrections | Remove out-of-focus items, fix rubrics, increase writing and authentic Turtle |
| Annual/post-exam plan | Feasible only with explicit prioritization | Account for four lost sessions and previously deferred topics |
| Hebrew and classroom usability | Structurally promising | Render and visually inspect local exported formats before release |

## 2. What was reviewed and what constitutes evidence

The primary source is the repository snapshot cited above: `class-progress.md`, `course-map.md`, `CONTENTS.md`, `README.md`, `docs/annual-strategy.md`, `docs/plan-to-mafmar-2027-03-15.md`, the ministry program audit and traceability documents, and individual unit strategies/plans, lessons, teacher notes, labs, homework and teacher keys. I inventoried 17 HTML lesson decks (265 slides), reviewed the lesson sequence and selected slide contents with particular attention to the upcoming lessons, and examined 34 student DOCX worksheets (17 labs and 17 homework sheets) and their accompanying answer material. Each lab has five questions and each homework has three. I examined all six assessment papers currently relevant to the plan (Q2, Q3, T1, T2, R1, R2), alongside their keys. Post-exam lesson and teacher plans were reviewed as plans, not as proof that final slides/labs exist for every topic.

The actual source PDFs `docs/ministry-source/focus-python-a-tashpaz-he.pdf` and `docs/ministry-source/python-a.pdf` were consulted, including PDF color metadata for the exclusions. Short Python checks were used to verify a strict-comparison maximum algorithm and odd-number countdown behavior. In addition, all 32 inline JavaScript blocks across the 23 retrieved lesson/assessment HTML files passed `node --check`; this is a syntax check, not browser interaction or visual validation. These are source/logic checks, **not** classroom observations or a complete runtime test of every example. I did not render and visually inspect every HTML slide or DOCX/PDF export on the local school computer. I cannot certify classroom outcomes or projector/print appearance from source structure alone.

References below are repository-relative; e.g. `units/u4-conditional-execution/teacher/L04-compound-conditions-notes.md`. Slide numbers refer to the displayed sequence in the relevant deck, not a PDF page. When a recommendation changes teaching order or marking, it is a suggestion for teacher approval, not an assertion that the teacher has already accepted it.

## 3. The actual calendar must drive the course

### 3.1 Upcoming dates as recorded in the current plan

The latest plan and progress record report P3 (4.3, `if`/`else`) taught to both grades on 27 December. There is no basis to treat that as a lost lesson. The next meeting is 3 January. The following is the working schedule in the revised plan, not the older schedule still embedded in some individual files.

| Date (2027) | Meeting | Course plan | My review / release condition |
|---|---|---|---|
| 3 Jan | P4 | Compound conditions, nested conditions, `elif` | Prior `if` mastery check; compact core lab |
| 10 Jan | P5 | `for`, `range`, basic step; Q2 (15 min) | Correct range rule, three small core tasks; do not try both full decks |
| 17 Jan | P6 | Mixed review 45 min; T1 45 min | One required task per station, valid writing assessment |
| 24 Jan | P7 | T1 feedback 15 min; counters 75 min | Counter before multiple counters; account for missed lab tasks |
| 31 Jan | P8 | Accumulator, average, min/max 90 min | Four patterns with explicit mastery thresholds; not five long programs |
| 7 Feb | P9 | No-parameter functions 75 min; Q3 15 min | Definition/call gate, actual execution, scope-appropriate Q3 |
| 14 Feb | P10 | Mixed lab 30 min; T2 60 min | Turtle must already have been introduced in combined contexts; fix 2-min overrun |
| 21 Feb | P11 | T2 feedback and gap closing, integrated Turtle | Data-driven groups, short checks covering the required Turtle families |
| 28 Feb | P12 | R1 rehearsal and feedback | Scope-correct, independently written program and authentic Turtle task |
| 7 Mar | P13 | R2 rehearsal and feedback | Distinct problems, not merely a repeat with changed numbers |
| 14 Mar | Final review | Consolidation, approved reference aids/logistics | No new examinable concept, short retrieval and error reflection |
| 15 Mar | MAFMAR | National exam | Confirm exact duration, format and permitted aids through school |

There are **11 remaining Sunday meetings = 990 minutes** from 3 January through 14 March. Only P4/P5/P7/P8/P9 introduce major new exam material. After the two 15-minute quizzes and the 15-minute T1 feedback slot, these five meetings provide **405 minutes** of new-content teaching and practice combined (90 + 75 + 75 + 90 + 75), not 405 minutes of frontal instruction. The remaining 585 minutes accommodate review, quizzes, tests, remediation and final preparation. The biggest danger is that seemingly small overruns consume the independent practice component first.

### 3.2 Separate actual teaching from repository readiness

`class-progress.md` records that 4.1 and 4.2 were split/taught over actual meetings and that 4.3 was a frontal/no-PC session. This is evidence of time and exposure, not evidence that every student can independently write `if`/`else`. For the two classes separately, record:

- Which lessons were actually delivered, minutes, mode (computer / paper / frontal), and which compulsory questions were completed.
- Which students can trace, modify and independently write each core construction; mark class readiness as secure / mixed / not checked rather than just taught.
- Which tasks were assigned after class and whether completed; do not automatically count assigned homework as learned content.
- Exam scope coverage separately from official annual topic coverage. A topic can be taught, still not mastered, and not examinable this year; these are different properties.

Recommend a 5–8-minute ungraded retrieval check at the start of P4. Give one `if` with false condition, one two-branch output prediction, and an independent 4-line age or temperature decision. The results determine how much nesting is safe.

### 3.3 Make one dated source of truth

Update and cross-link the following instead of maintaining divergent calendars:

| Document | Current inconsistency or risk | Correction |
|---|---|---|
| `class-progress.md` | Earlier prose still describes the last review slot as undecided, alongside newer decisions; some topic/assessment identifiers reflect older versions | Make the latest dates and status authoritative at top; move superseded records into dated history |
| `course-map.md` | Some summaries still treat 14 March as free; old hour ledger conflates official allocation, planned and delivered | Mark final preparation assigned; publish current remaining minutes and both class records |
| `docs/plan-to-mafmar-2027-03-15.md` | Build-status table and task/time descriptions lag newly produced material; mixed lab/test timings stale | Update state of each asset and its exact required student work; retain the fixed dates |
| `docs/annual-strategy.md` | Old exam/sequence assumptions (including May/full-course-before-exam) no longer match March plan | Link the current plan; label old strategy superseded or revise it |
| Assessment teacher keys | Old dates for T1 (24 Jan), T2 (21 Feb), Q3 (14 Feb), R1 (7 Mar), R2 (14 Mar) survive in guidance | Change to current schedule above; align Q2 administration order and revision dates |
| Export inventory | Repo built ≠ local export exists ≠ handed to students | Generate dated checklist with source SHA, output filename and released revision |

These are not requests to retcon history. Keep historical facts and previous versions as such, but prevent them from being mistaken for the current plan.

## 4. Ministry curriculum and national-exam alignment

### 4.1 Two authorities, two different goals

The official annual program establishes a broad course of approximately 60 academic hours (2,700 minutes in the program's 45-minute convention, including 16 theory and 44 practical academic hours). The focus for this year's national exam is narrower. The plan correctly prioritizes the focus before March, then returns to strings, `while`, nested loops, parameterized functions/scope and events. Avoid presenting the annual allocation as delivered hours: the available school calendar and interruption records are the operational constraint.

The focus PDF explicitly says that **topics written in red will not appear in the exam**. The actual color metadata confirms red `not`, `while`, nested loops, the entire strings chapter, random number generation, Chapter 8 (parameterized functions/global), and Chapter 9 (events). No-parameter definitions and calls from the introduction are a distinct topic from later parameterized functions; the rescue lesson P9 is justified for the former.

### 4.2 Corrections for `not` and Turtle

- Q2 and T1 include `not`, and the topic remains in T2, R1 and R2. Its inclusion in the already-taught course is not an error in itself. Inclusion in a focus-aligned mock as a required scored item is an error unless the official guidance changes. Replace it with `and`/`or` or a comparison inverse in mocks; retain an explicitly labelled full-course extension or diagnostic question if desired. Do not silently change past grades.
- The same PDF marks the headings **הוראת משתנים באמצעות Turtle**, **הוראת תנאים באמצעות Turtle**, **הוראת ביצוע חוזר באמצעות Turtle**, and **הוראת בעיות אלגוריתמיות באמצעות Turtle** red. The teacher's existing decision is that combined Turtle problems remain relevant to preparation. These headings are phrased as teaching approaches, not necessarily a prohibition on a question applying previously taught commands. I would not override that teacher decision from the heading alone. Document the distinction and obtain authoritative clarification on whether a combined problem can assess both constructs. Until clarified, teach the small transfer activities below anyway (sound pedagogy), but label the mock blueprint's combined scope as teacher-confirmed, not proven by the PDF. Do not introduce parameterized Turtle functions pre-exam merely because Turtle is relevant.
- Verify that basic coordinates, absolute/relative movement, heading, pen state and notation of the exam have actually been taught. The introduction/turtle unit includes a 2.4 coordinates deck and lab, but the class progress sequence does not clearly show 2.4 delivered. A built artifact is not evidence of instruction. Include an early diagnostic and fill the gap if needed.

### 4.3 Suggested exam-alignment matrix to maintain

For each focus objective, create columns `official source`, `taught G7`, `taught G8`, `independent task evidence`, `T1/T2/R1/R2 question`, `remaining gap`. Include identifiers for variables/types/arithmetic/input-output, comparisons, `and/or`, `if`/`else`/`elif` and nesting, finite `for/range`, counters, accumulators, average, min/max, no-parameter definition/call, Turtle movement/pen/position/heading and approved combinations. Maintain a distinct row for excluded/enrichment skills. This is more defensible than tagging every worksheet as aligned with the whole curriculum.

## 5. Lesson-by-lesson pedagogical and technical findings

### 5.1 Earlier lessons (Units 0–3): preserve the foundation, fix artifacts

| Location | Finding | Correction |
|---|---|---|
| U0 setup | Installation/home computer access may differ among families. File naming is a school convention, not the complete set of valid Python filenames. Several templates are hard-coded to G7 although the material serves both grades. | Offer classroom/school alternative to home installation; say “our class naming convention”; choose grade-neutral or grade-specific filename. |
| U1 first program | Introducing named functions can be motivating, but later progress shows retention is not secure and early worksheets may deliberately omit `def`. A stated objective to define/call cannot be deemed achieved from reading the teacher's demo. | Preserve the early preview as a preview. Verify independent definition and call at P9. |
| U2.1 geometry, slide 13 | “Sum of turns 360° to return to the original heading” is valid for one full revolution; 0° and 720° also return to the same heading. | Scope the claim to one revolution / traversal of the simple shapes taught. |
| U2.2 pen appearance, slides 4 and 7 | A drawing function defined as `def warm_up():` / `def dashed_road():` alone does not draw unless invoked. The prompt about deleting the second `pendown()` must follow the real pen state: the following forward movement remains pen-up until the next successful `pendown()`. | Add calls or explicitly say “assume the function is called.” Verify the number of visible segments by tracing the command sequence; do not equate forward calls with visible strokes. |
| U2.4 coordinates and exam notation | Deck/lab exist but delivered status is unclear. | Short paper-coordinate task with start position, direction and pen state; document evidence for both grades. |
| U3.1–3.2 | Revised first variables deck includes input/conversions, while 3.2 and the teaching history treat input as first introduced there. Historical notes mentioning `char` may conflict with Python's actual `str` model. | Distinguish revised future delivery from actual historical order; use `str`, including a one-character string; do not introduce a separate Python `char` type. |

These are mostly maintainability and accuracy corrections, not reasons to reteach all earlier units. Retrieval should be cumulative: ask students to calculate, predict and write a tiny program from an everyday situation, not to recite the whole vocabulary list.

### 5.2 P4 — compound conditions, nesting and `elif` (3 January)

**Sources:** `units/u4-conditional-execution/lessons/L04-compound-conditions/slides-draft-he.html`, teacher notes, current lab/homework and keys. The new 20-slide deck makes useful distinctions between compound conditions, nested decisions and mutually exclusive alternatives. This is a lot for one meeting immediately after a no-PC lesson on `if`/`else`.

**Technical corrections before use:**

- Slide 10: separate failure messages do not make nesting logically mandatory. An `if`/`elif` chain can distinguish the failures too. Explain why nesting is a useful representation for a decision that occurs *only after* another condition succeeds; do not say that it is the only working implementation. Q4 can explicitly require nesting for the learning objective.
- Slide 14: the example description of three separate `if` statements (including an “always” case) conflicts with the claimed two messages. Make the actual third predicate explicit (e.g. `score < 30`), or compare just two independent conditions versus an `elif` chain. Run the input used on the slide and show its exact output.
- Slide 15: in Python `else` attaches to the appropriate `if` at the same indentation level, not merely whichever `if` is nearest in the text. Use alignment guides rather than vague proximity.
- Slide 16: replace “the program stops there” with “the selected branch ends; execution continues after the whole conditional.” Students otherwise confuse branch exit with program termination.
- Lab shape classifier: the description suggests square/triangle only but the tests include circle. Specify any string is allowed; invalid shape is a meaningful test. Add boundary tests at size 19, 20, 200, 201 where the stated limits are inclusive.
- The max-of-three challenge key overstates the necessity of `>=`. The following algorithm uses strict comparisons and correctly returns the maximum even for ties because of its final default branch. Tested for all 125 triples over −2…2. It is a valid alternative within taught constructs:

```python
if a > b and a > c:
    print(a)
elif b > c:
    print(b)
else:
    print(c)
```

  The key should judge the result and requested structure, not mechanically search for `>=`. Test pair ties (9,9,1), (9,1,9), (1,9,9), all equal, and all negative. Fix the key's description of the wrong `and` in the invalid-age condition: it fails to catch invalid ages, not valid ages.

**Lab and pacing:** five questions currently span a compound AND check, shape classification, ticket pricing, nested movie selection, and the max-three challenge. This is a suitable *bank*. The teacher notes still budget old checkpoints as though they were the full live lab. The max-of-three extension alone carries 25/100; that is a substantial penalty if it is treated as optional only in the verbal instructions. Label the required core on the student sheet and distinguish formative completion from the challenge grade. A suggested sequence:

| Minutes | Action / evidence |
|---:|---|
| 0–8 | Retrieval of 4.3: write and trace simple `if/else` independently |
| 8–20 | Compound comparisons, predicted outcomes and immediate boundary example |
| 20–35 | One nested decision, with one independent tracing/edit question |
| 35–48 | Contrast independent `if` and mutually exclusive `elif`; run/check one case |
| 48–80 | Core lab: Q1 plus Q4 (nested) and Q3 (pricing), adjusted to actual pace; Q2 flexible, Q5 extension |
| 80–90 | Short independent exit ticket, correction, save |

If the opening check is weak, keep Q1 and one branch-writing question as essential, demonstrate nesting carefully, and carry one further task as optional homework. Add a real Turtle branch micro-example only if it replaces rather than extends another task (e.g. choose pen color based on a previously computed value using already known commands). The exact sequence/timing above is my proposal; the teacher can select a different equivalent core if classroom data warrants it.

**File collision:** the revised 4.1 and 4.2 labs both tell students to save `G7_U4_M1_Booleans_<Name>.py`, even though their homework files are distinct. Rename lab filenames to, for example, `G7_U4_L01_Comparisons_<Name>.py` and `G7_U4_L02_Connectives_<Name>.py` (and G8 equivalents) so a completed lab is not overwritten. Synchronize decks, worksheet, submission instructions and keys.

### 5.3 P5 — finite loops / range with step (10 January)

**Sources:** `units/u5-loops/lessons/L01-for-loops/` and `L02-range-with-step/`, both five-question lab sets, notes and Q2. Good sequence overall: understand repetition, predict iterations, then control start/stop/step. The plan explicitly parks the remainder of the step deck (including richer Turtle and Boom7 content) rather than pretending to finish two full decks. This is an important decision, but must propagate to the lab, homework and assessment.

- L01 slide 14 says the stop is the “last value in parentheses.” It is the second argument in `range(start, stop, step)` and is excluded. For the one-argument form it is the only argument. Correct this before the step lesson; include `range(2, 8, 2)` → 2, 4, 6 and `range(5, 1, -2)` → 5, 3. Distinguish the loop variable (current value) from count of iterations.
- L02 lab Q2 asks for `n` down to 0 in steps of −2 and claims 0 is included. For odd nonnegative `n`, `range(n, -1, -2)` ends at 1. Tested `n=7` → 7,5,3,1. Either constrain input to even nonnegative values, or say it ends at 0 or 1 depending on parity. Include an odd case and zero.
- L01 notes allocate time to six lines, sum to n and countdown; the revised worksheet instead has five numbered problems (repeat/exercise, squares, bounded range, ticket total, kilometers). L02 has another five. Do not assign both whole labs in the pre-exam meeting. Align exact question numbers to the live example and the assessed skill.
- `+=` appears in a required lab/homework task while the lesson emphasizes the explicit `total = total + value`. Accept both after instruction unless the question specifically tests the shorthand as a syntax objective. Use the long form first to expose the old/new variable mental model.
- A real Turtle square using `for ... in range(4)` is an excellent two-to-five-minute demonstration using familiar commands. Have students predict the number of forward/turn operations and final heading. Do not delay all such transfer until P10.

Proposed pacing: 0–10 repeat a small visible operation and predict; 10–25 introduce `range(n)` and `range(start, stop)` with trace; 25–40 independent 2–3 small tasks including start/stop and indentation; 40–50 step and descending range only; 50–65 one step task and one simple running-total demonstration/practice if ready; 65–75 brief independent loop exit/save; 75–90 Q2. If Q2 is instead intentionally held at the start (key currently implies that), adapt the schedule and use a content scope that reflects prior learning; do not teach-loop-score it before teaching loops. A running total is a meaningful prerequisite for the later pattern unit, but a very weak class can see one model and defer deep accumulator treatment to P8. No quiz should consume the time that proves students can write a basic `for`.

### 5.4 P6 — mixed practice and T1 (17 January)

`units/u5-loops/teacher/p6-mixed-lab-notes.md` currently schedules seven program tasks across three stations with 42 minutes of work inside a 45-minute session. This is optimistic for age 12–14, especially following one introduction to loops. Require one small task per station, put further tasks in an explicit challenge bank, and reserve transfer/saving time. Include one truly independent write each for branching and iteration. Avoid handing out the identical ticket-pricing problem immediately before testing the same task in T1; that assesses rehearsal rather than transfer. Use a new comparable context and distinct boundaries.

Run T1 for its stated 45 minutes, not after an elastic lesson. Fix the scoring and scope issues in §7. Use items to decide who needs help, not to declare complete national-exam readiness.

### 5.5 P7 — counters (24 January)

`units/u7-algorithmic-problems/lessons/L01-how-many-times/`: the counter pattern is the correct next conceptual step. Make the representation tangible: before/after table with `count`, current value and condition. Show why initialization is outside the loop and the increment inside the condition. Contrast count with sum using the exact same input sequence. No list syntax is required.

- The slide-3 recap of for+if versus range with step should not claim that both perform an individual test of every element: stepping generates the appropriate sequence without testing each skipped value. They may yield the same result for a suitable problem, not use the same algorithm.
- The debugging slide with two interacting mistakes is a useful stretch, but use one mistake at a time first (initialize inside the loop or increment outside the condition). Have students diagnose rather than just copy the correction.
- The new lab includes negative counts, pass counts, parity/two counters, survey/three counters and a coins challenge; the teacher notes describe only a smaller/older selection. In the 75 minutes after T1 feedback, model negative/pass counts, set one independent core of each style, then choose parity **or** survey as the third core depending on time. Further tasks remain enrichment. Using a one-character `y`/`n` comparison is prior `str`/input knowledge, not license to assume string iteration or lists are taught.
- Begin Turtle transfer now: count how many iterations draw a specified color in a small familiar drawing. Use approved, previously known Turtle commands and simple finite loops only; no random, nested/while or parameterized function requirements.

### 5.6 P8 — sum, average and extrema (31 January)

`units/u7-algorithmic-problems/lessons/L02-sum-average-and-extremes/`: this is one of the highest cognitive-load lessons. Four algorithm families inside 90 minutes are feasible only with an extremely controlled progression and cumulative concepts. The 16-slide deck, five-question lab (sum, average, filtered donation, min/max, temperatures) and 35+55-minute notes need one shared core. Do not attempt every old and new task.

- Show the identical input series used to calculate `count`, `total`, `average`, `maximum` and `minimum` with small incremental changes. Make the `count`/`total` distinction explicit. The schematic `total += value` (slide 8) should say where `value` comes from or be labelled a pattern rather than runnable code.
- Maximum and minimum both need worked models. Slide 11 emphasizes maximum; explicitly mirror it to minimum. Teach initialization from the first valid input (and require a positive count), not arbitrary zero: all-negative maximum and all-positive minimum expose the bug.
- Average of a known fixed positive number may use `total / n`; not every average needs a second running counter. If selecting only qualifying values, update count and total together and handle the zero-qualifying case. Avoid zero division and say when the number of inputs is constrained. Do not introduce filtered average as mandatory if not actually taught.
- Suggested core: one pure sum/average task, one filtering-and-accumulating problem, one min/max (or min then max adaptation). For slower learners, provide the trace table but not the code skeleton in the final check. Challenge students adapt to a Turtle distance total without new APIs. Test negative, positive, equal values, one value, zero matches where applicable.

### 5.7 P9 — rescue no-parameter functions (7 February)

`units/u8-functions-parameters/lessons/L00-functions-exam-scope/`, teacher notes, assessment. This targeted 13-slide lesson is necessary even though functions appeared in early Turtle examples. No parameters or return values are needed to meet the stated pre-exam scope. A student must distinguish definition from execution, the indented body from top-level statements, and call order from definition order.

- Model a smallest possible function with one `print`, define it but do not call it (no output), then add the actual external call. Predict before running. Introduce `main()` later as a convention, not magic or a reserved Python name. If the lesson requires a `main()` that calls named functions, a top-level `main()` must also be called for the demonstrated program to run. Several lab/key criteria mention only defining `main` and calling subfunctions in it; explicitly check the external call for Q2–5 and relevant homework. Accept direct calls if the problem does not require `main`.
- The name-selection slide (slide 7) should show what a function actually does before asking which name represents it. Reverse the relative ordering of the easier lab Q4 and the more complex Q3 for classroom practice. The five-question lab cannot all be mandatory in the 50-minute practice period; use a simple definition/call, a repeated call / two functions, and one loop or known-Turtle function as core. The rest is practice/extension. Ask every student to write a new function and invoke it without a provided `def` scaffold before considering the objective secure.
- For the integrated Turtle example, wrap an already understood sequence of Turtle instructions in a no-parameter function and actually call it. Do not use parameters just to make the example elegant. Quiz Q3 must not inadvertently introduce later course constructs; see §7.

## 6. Integration, remediation and readiness gates

### 6.1 P10 and P11 must not become the first encounter with integrated Turtle

`units/u5-loops/teacher/p10-mixed-lab-notes.md`: the current plan specifies 0–2 introduction + three 10-minute stations = 32 minutes, leaving 58 for a 60-minute T2. There is no transition allowance. The Turtle station expects an input decision, square/triangle drawing, multiple tests and an optional polygon in ten minutes; this is new transfer for many students, not simple review. The plan claims coverage of combined functions as well, but the station as written does not ensure a genuine function+Turtle task.

Change the pre-test block to 0–2 framing, three 8-minute required station problems, and 4 total minutes of transitions/checks = 30. Each station gets one assessed micro-task only. Provide extension ideas separately and stop on time. Preserve the full scheduled test duration.

Proposed distributed integration (4–6 minutes each, substituting for an existing demo or exercise rather than adding time):

| Meeting | Previously taught Turtle + current programming idea | Independent evidence |
|---|---|---|
| P4 | Choose one of two pen colors or distances using a condition | Predict at the boundary; write or edit the decision |
| P5 | Repeat a known square-drawing pair of commands with `for` | Iteration count, final heading and actual loop body |
| P7/P8 | Count selected strokes or total the distances of a finite sequence | Trace count/total and drawn segments; correct a bug |
| P9 | Package a previously drawn figure in a parameterless function | Define and call it, predict actual output/drawing |
| P10 | Short mixed transfer check, not new teaching | One prompt per station matched to actual prior learning |
| P11 | Diagnose the gaps visible in T2 and Turtle tasks | Quick checks of conditional, loop and function transfer, then targeted practice |

P11's reserved Turtle block is valuable. Its current optional choice among integration families risks leaving one or more families unpracticed. Check every required family briefly, then spend the remaining time on the largest actual gap. Keep the teacher's discretion to choose remediation according to class results. For each class record misconceptions, number of students independently correct, and next action; do not force a generic fix if class data points elsewhere.

### 6.2 A small progression gate for each new family

| Family | Student must independently be able to… | Common misconception to test |
|---|---|---|
| `if` / `elif` | write a decision from words and trace equality boundaries | `=` vs `==`; more than one branch; indentation |
| finite `for` | predict values and write a loop with correct endpoints | inclusive stop, count vs last value, body vs after-loop |
| counter | initialize once, increment only on match | resetting each iteration; incrementing regardless of condition |
| total/average | update from input, distinguish count/sum, divide at correct time | overwriting instead of accumulating; zero count |
| extrema | initialize from data and compare correctly | zero initial value; incorrect update direction |
| function | define and invoke a short parameterless function | definition equals execution; missing parentheses/call |
| Turtle | infer position/heading/pen, use a known command in an appropriate structure | turn versus move, pen-up motion, current vs absolute position |

A two-minute trace followed by five minutes of independent writing provides better evidence than asking whether the class understands. Use a progression of worked example → completion → modify → independent program, with a worked example removed from the last step. Photograph or collect the small paper task when computers are unavailable. Do not use the student's ability to copy a long example as a proxy for independent authorship.

## 7. Assessment audit: Q2, Q3, T1, T2, R1, R2

The current assessment suite is extensive and the decision to use short quizzes, broader chapter tests, then two rehearsals is sound. The exercises are generally readable and offer useful scaffolding. Nevertheless, **the claims about exam preparation need stronger assessment validity**. An assessment can be mathematically correct yet misrepresent the domain it is meant to measure.

### 7.1 Individual findings and fixes

| Assessment | Finding | Recommended correction before release |
|---|---|---|
| Q2, 15 min | `not` is taught but excluded by the focus; the current administration order differs between plan and key. | Decide whether it is full-course feedback or an exam-core quiz; use focus-only scoring for a MAFMAR-readiness measure. Align actual timing and prerequisites. |
| T1, 45 min / 40 pts | The new programming portion is very small: Q10 (4 pts) is the principal blank-page loop write. Q4's 4-point header and the key's three one-point parts do not reconcile. Q3 asks for an output but key splits computation/result. The ticket-pricing problem is too close to the immediately preceding practice. | Add independent branch writing as well as finite loop writing, replace identical practice story, and correct Q4 allocation (e.g. 1+1+2 if justified by the parts). For Q3, accept full correct output when no working is requested or explicitly ask for working. If `not` remains a full-course component, clearly separate its score. |
| Q3, 15 min | Q2 `for value in values` and Q5 `for coin in coins` require unexplained iterable variables/list-like concepts beyond the taught range/input method. Q5's “1⅓≈” per-entry mark invites ambiguity. Many individual answer cells (~25) in 15 minutes. | Use an explicitly taught `range`+`input` arrangement or provide the known data without silently teaching a new collection construct. Set an exact scoring rule (e.g. one per entry plus separately specified consistency, or exact thirds without rounding mid-question). Pilot timing; reduce redundant cells. |
| T2, 60 min / 66 pts | Q5 has `not` and 5 points for four parts with an all-correct bonus (double penalty for one error). Q2 output-only instruction/rubric mismatch. Only Q10+11 (14/66 ≈21%) principally require a full written program. Q12 Turtle question is largely range calculation (9 lines, last distance 180). Teacher key suggests omitting Q3 if time is short. | Focus-only version: replace `not` and score questions proportionally; clarify required working or accept correct bare answer. Use Turtle-specific reasoning (heading, pen state, position or actual command construction). Do not change the test after starting; agree on a reduced version beforehand and normalize its mark consistently for both classes. |
| R1, 45-min rehearsal / 51 pts | Still includes two `not` expressions. Q9 average 13.33 versus standard Python `13.333333333333334` unless output formatting is specified. Q10 code includes comments and ellipsis in place of actual Turtle commands: effectively a branch test, not a drawing assessment. Q9 program writing (8/51 ≈16%) is too small a fraction for a balanced paper unless official exam weighting says otherwise. | Remove excluded items; explicitly accept approximate/standard Python output where formatting has not been taught. Provide executable known-command code or ask students to supply actual drawing commands; label pseudocode as such if intentionally used. Include another short independent construction in approved scope. |
| R2, 45-min rehearsal / 53 pts | Two `not` expressions. Q9 key uses `None`, `is None`, short-circuit `or` although the taught solution uses first input and comparison; student alternative recognized, but canonical solution should be taught pattern. Q10 does not include `import turtle` (can be an excerpt); square + roof movements do not necessarily create a placed house. Turning 720° is total magnitude, not net heading change. Program writing 8/53 ≈15%. | Use canonical taught extrema approach and explicit initial values. Specify whether import/context is assumed; ask exactly which figure/position/heading results and distinguish total turn magnitude vs final heading. Replace `not`, diversify writing/transfer demand. |

Assessment keys also need the date corrections in §3.3; in particular R2 guidance that allocates part of the session to last-minute logistics/approved aids should move to the 14 March final review. Parts of that review can still happen at R2 if they help feedback, but do not reduce the rehearsal unexpectedly.

### 7.2 Why the current mix is not enough

Output prediction, tracing and Boolean evaluation are appropriate for novice programmers and for paper exams. But the teacher needs to know whether students can design the code. T1's principal independent loop writing is only 4/40 = 10%. T2's two main full-writing problems are 14/66 ≈ 21%; R1 and R2 the main writing tasks are ~16% and ~15%. These figures describe *full-program writing as observed in the paper*, not the proportion of all activities involving code. I do not claim the official exam has a particular required weighting; no official blueprint with weights was established in this audit. Nonetheless, for our own classroom evidence, the balance is too shallow for a confident assessment of independent programming skill.

Some tasks across T1, T2, R1/R2 repeat structurally similar numeric traces and packing calculations. Students may remember the pattern with minor number changes. Retain a few anchor item types for comparison but use substantially different contexts or ask for an independently written solution in the second rehearsal. A stronger distribution would sample the following, without adding more raw questions:

- At least one complete, short input → conversion → arithmetic → output program. Arithmetic traces alone do not verify this chain.
- One independent conditional, including a clearly defined equality boundary and mutually exclusive outcomes.
- One finite-loop program, perhaps with a running count or total; ensure the problem does not require implicit lists or extra string operations.
- One small extrema/function task selected according to the focus and actual coverage. Use taught first-value initialization.
- One authentic basic Turtle reasoning or writing task; in a combined problem, supply a drawing/starting heading or known API context and actually assess the drawing commands. At least one coordinates/heading/pen-state question must be present across the rehearsal sequence.
- A short debugging/trace item, and direct expression reading, rather than losing all the existing strengths.

**Candidate questions, illustrative rather than an official blueprint:**

1. Read an integer number of tickets, calculate total cost with a given unit price, print the result. Supply clear input domain; no unstated formatting requirements.
2. Given a temperature, print one of three category messages, with explicit boundary cases; write the entire conditional.
3. Read five scores and print the number at/above 60. Ask what would change to print their total instead (only if both patterns have been independently practiced).
4. Given a Turtle facing east at (0,0), pen down, predict the position and heading after a short finite loop; or fill the two actual drawing commands. Specify direction and whether a turn is clockwise, and explicitly distinguish final heading from total degrees turned.
5. Define `report()` to print two named lines, then call it twice. Predict/verify the number of printed lines. If assessing organization with `main`, require it and the top-level `main()` call explicitly.

These are not intended as replacements without teacher review of the exact official allowed scope. They establish the kind of independent evidence the current package needs.

### 7.3 Assessment engineering checklist

Before each release, the author and teacher should perform the following pass:

1. Verify the exact topic set against the exam focus and the **actual class progress** for the assessment date. Mark explicitly anything assessed as broader course knowledge.
2. For each question, cross-check stem, sample data, exact expected output, admissible answers and numeric marks. The sum of part marks must equal the question and paper headers. Reject subjective after-the-fact bonus conditions.
3. Execute each complete runnable answer and boundary tests. For code fragments, state initial variables, import assumptions or supplied helper definitions. For Turtle, verify actual drawing or trace pen/position/heading; comments cannot substitute for required code.
4. Accept equivalent correct solutions within allowed constructs unless a specific construction is the stated assessment objective. Never require an untaught idiom in the marking scheme; include equivalent valid alternatives.
5. Time from a learner's perspective: print-paper reading, Hebrew/English switching, actual calculation, writing, revising and saving. A teacher or AI solving rapidly is not a validated timing pilot. If reducing a test, predefine the form before administration.
6. Ensure prompt IDs and answer spaces match the teacher key after edits. Confirm correct right-to-left layout, explicit code left-to-right, readable relational operators, and nonreversed line numbering.
7. Analyze per objective, not simply total score. A student with a good tracing score but blank independent-write solutions has a specific gap. Use Q2/Q3 formatively; T1/T2 diagnose; rehearsals establish readiness by construct, not an estimated national grade unsupported by evidence.

## 8. Post-exam course plan: resolve the four-meeting deficit now

The revised calendar provides **12 × 90 = 1,080 minutes** after the national exam, compared with the earlier 16 × 90 = 1,440-minute proposal. This is a loss of **360 minutes, four meetings, 25%**. It is not enough simply to combine pairs of original 90-minute lesson titles into one slot and retain both instruction and labs. The current map does a helpful first pass; the following edits make it teachable.

### 8.1 Proposed workload-aware plan

The dates and original combined topics below follow the repository. My suggested emphases, time splits and release decisions are proposals, not a revised school timetable. Verify whether 20 June is still a normal lesson day and whether any additional disruptions are expected.

| Date | Current topic(s) | Recommended design of the 90 minutes |
|---|---|---|
| 21 Mar | 5.3 `while` | 10 review of finite loops, 25 model and trace condition-controlled repetition, 40 small programs including safe termination, 15 independent check. Fold in deferred while/donation pattern as an appropriately small application, not a parallel extra lesson. |
| 28 Mar | 5.4 nested loops | Concrete rows/columns pattern, one inner/outer trace, one working program. Recover the deferred richer step/Boom7 pattern as retrieval if students have not learned it, not another mandatory deck. |
| 4 Apr | 6.1 strings/indexes | `str` as a sequence, length, zero-based positions and bounds; trace then independent access. Avoid overloading with every string method. |
| 11 Apr | 6.2 string operations | Concatenate/form messages, traverse characters (only now), count a matching character as transfer from 7.1; explicitly recover parked counter-with-strings material. |
| 2 May | 6.3 + 6.4 slicing and tools | 8 recall, 35 slicing start/stop/step with safe examples, 20 selected frequently useful methods, 22 common mini-task, 5 exit. Additional methods as optional reference/practice, not full coverage. |
| 9 May | 7.3 randomness | Explain bounded random output, repeated trial and simple simulation, use familiar counters. Avoid treating one output as a guaranteed result. |
| 16 May | 8.1 + 8.3 functions/parameters | 10–15 no-parameter recap, 25–35 explain arguments/parameters through a visible effect, 35–40 write/modify practice, exit. Use one known Turtle building block as the bridge. |
| 23 May | 8.4 scope | Trace local versus outer names, then parameter-based repair; introduce `global` only within the prescribed curriculum and explain why parameter passing/local state is preferable when feasible. No return-value requirement unless authorized scope. |
| 30 May | 9.1 + 9.2 events/listeners, click Turtle | One model callback/listener, then one specific click response; define callback versus call and program lifetime, not two unrelated full decks. |
| 6 Jun | 9.3 + 9.4 screen click, keyboard | Treat as increments of one interactive mini-game; explicitly teach coordinates and keyboard focus. One input interaction independently correct, second transfer; extensions if time. |
| 13 Jun | 9.5 timers | Safe timer/event-loop model, one moving behavior. Reserve part of class as an independent project checkpoint; timer complexity is an extension if core event behavior is weak. |
| 20 Jun | 9.6 final checkpoint | Showcase, individual explanation/modify task, evidence of authorship and make-up/recovery. If no reliable 20 June meeting, make 13 June the practical endpoint and timer extension optional. |

### 8.2 Explicitly resolve coverage gaps rather than claim full coverage

- The old 6.3 plan uses nearly a whole lesson for slicing, so bundling 6.3 and 6.4 does not deliver two full lessons. The proposal focuses key knowledge and reduces supplementary method breadth. If official required breadth exceeds the selected methods, document the gap and find a separate slot or explicitly supported independent practice.
- 8.2 (building blocks with Turtle / functions) is not clearly given a dedicated meeting. P9 covers a no-parameter function rescue and some Turtle integration by teacher decision, but that is not automatically all of 8.2. Checklist the exact remaining objectives and teach them in the 16 May function bridge or the event-project warm-up. Mark only the actually achieved outcomes.
- The remainder of 5.2 (richer step, end behavior, Boom7, polygon mechanics) is parked pre-exam but not assigned a visible slot post-exam. Integrate one selected task into loops retrieval or Turtle-based event practice; separate core Python `range` semantics from optional thematic extensions. The prior 7.1 string-counter and 7.2 while/donation ideas likewise need named landing places.
- Event callbacks and timers are conceptually new, not just more Turtle commands. A beginner who cannot distinguish a function object supplied to a listener from an immediate call will struggle. Use one small evolving project (e.g. a controllable character with click and key response), not a succession of unrelated projects. Park extra combinations when foundational behavior is not stable. Warn that there may be different Turtle callback signatures and focus requirements; test the exact environment used in school before distributing labs.
- The annual practical-hours weighting should guide every merged lesson. Protect at least one independent task in each meeting; two full sets of slides and two full lab sets are not realistic. For combined meetings create **one coherent deck and one core worksheet**, with optional links to the original units. Keep original materials for other calendars.

The calendar can support a meaningful broad course if these are explicit reductions and integrations. It cannot guarantee the full original 16-meeting depth in 12 sessions. If the official annual requirement is non-negotiable, the teacher must arrange additional teaching/support time or agree a formally prioritized plan; homework alone cannot be assumed to compensate for a 360-minute supervised shortfall.

## 9. Labs, homework and Hebrew presentation

The new standard of five questions per lab and three per homework is consistent across all 17 reviewed sets. This is a useful editorial baseline, not a pedagogical requirement that every child finish all five in one period. The main change I recommend is **role labels instead of uniform mandatory completion**: חובה בכיתה (core), תרגול נוסף (extra practice), אתגר (challenge), שיעורי בית (where relevant). Make that distinction explicit in both the worksheet and key. For formative labs, core mastery can be checked independently of optional enrichment; if the lab is graded out of 100, supply a clear, fair route to full credit on required work. A difficulty ramp such as Q1 trace/modify → Q2 small write → Q3 core transfer → Q4 stretch → Q5 extension is more valuable than five equally sized programs. The teacher may choose different core questions during a lesson, but should specify them before marking.

**Hebrew:** The DOCX source audit found bidi paragraph properties for the Hebrew worksheet text; the new structure is an improvement relative to the earlier misordered lab output. This is not proof that the rendered exports are correct. Mixed English/Python in a Hebrew line can still reverse punctuation, operators, parentheses, arrows or filenames, and lines can wrap differently in Word and PDF. Before classroom release:

- Render each *actual local export* in the software used at school (Word/LibreOffice and PDF viewer, as appropriate). Check one page at a time, especially tables, long filenames, questions with `>=`, `!=`, `range(2, 8, 2)`, underscores, mixed numeric boundaries, and code blocks.
- Use RTL for prose/numbered instruction containers and explicit LTR for inline code, filenames, console output, code blocks. Right-align Hebrew where appropriate and left-align code regardless of enclosing RTL. Keep existing good bilingual practice, don't translate reserved words as if they were valid Python syntax.
- Use proper Hebrew-capable text fonts and monospaced code. Keep consistent question numbering, no orphan headers, sufficiently large answer spaces for paper work, and no split code block across pages. Verify tables follow a deliberate RTL column order but expression cells remain LTR. Check copying code from HTML/PDF does not insert invisible bidi control characters into runnable syntax.
- Verify print page size and projector readability in the actual school environment, offline behavior, navigation/answer reveal and keyboard controls if used. A successful source audit does not certify those visual or runtime properties.
- Align filenames with actual grade and lesson IDs. Never allow separate assignments to save over one another; the 4.1/4.2 collision identified in §5.2 needs immediate correction.

Hebrew terminology should remain consistent (`תנאי`, `ביטוי בוליאני`, `מונה`, `צובר`, `לולאה`, `הגדרת פונקציה`, `קריאה לפונקציה`), while explanatory language should target what the computer does, not just names of constructs. One short question like “מה יקרה אם הערך שווה בדיוק ל־20?” is often more useful than another dense rule slide.

## 10. Proposed prioritized correction backlog

Use this as a change/review queue for the content author (Claude or another author) rather than an instruction to redesign all materials. Keep source files and teacher's known choices unless a correction demonstrably improves them. For each change, return the old/new file, why, verification evidence and whether a downstream lab/key/export changed. If disagreeing with a suggestion, give the pedagogical or technical reason and a better alternative.

| ID / priority | Owner area | Action | Acceptance / validation |
|---|---|---|---|
| A01 **P0 before Jan 3** | P4 deck | Correct slide 10 necessity of nesting, slide 14 independent-branch output, slide 15 indentation, slide 16 continuation wording | Exact displayed code/answer agrees when run or traced; no false absolute claims |
| A02 **P0 before Jan 3** | P4 lab/key/notes | Correct max-ties rule, invalid-age explanation, shape input domain, boundary tests; set required subset and challenge grading | Try equal and unequal signed triples; verify 19/20/200/201; time budget sums to 90 |
| A03 **P0** | 4.1/4.2 files | Separate duplicate lab save names, ensure G7/G8 applicability | Deck, lab, key and submission instructions use identical unique IDs |
| A04 **P0 before Jan 10** | P5 content | Correct stop argument rule; odd descending step; explicitly assign actual lab questions; clarify shorthand policy | Example outputs match Python; no ambiguity for odd/zero input; 75+15 min budget |
| A05 **P0 before next assessment release** | Exam scope, Q2/T1/T2/R1/R2 | Remove or segregate `not` from exam-focus score; confirm Turtle interpretation; Q3 avoid untaught iterables | Focus checklist shows no unapproved assessed objective; teacher-approved combined-scope note |
| A06 **P0 before T1** | T1/Q2 rubrics | Fix T1 Q4 part totals, correct output vs working instructions, writing balance and distinct practice context | Every part earns well-defined points, paper total matches; sample answers tested |
| A07 **P1** | Course plan + progress + dates | Sync dates, built status, actual per-grade progress, 14 March assignment and keys | Single canonical schedule linked by each note; no conflicting active date |
| A08 **P1 before each meeting** | P7/P8/P9 | Map each core task to time, add boundary/negative tests, require actual function call | Mandatory core can fit; optional clearly marked; all example programs runnable or explicitly fragments |
| A09 **P1 pre-February** | Turtle integration / P10/P11 | Insert distributed mini-applications; fix 30/60 split; diagnostic-based remediation | Real drawing code/trace in each intended integration, no future syntax; 30 + 60 = 90 |
| A10 **P1 before T2/R1/R2** | Assessments | Correct T2 Q5/Q2 scoring, R1 Q9/Q10, R2 Q9/Q10, improve independent construction, coordinates/heading and distinct transfer | Exam blueprint filled; totals/expected output checked; pilot time and print formatting |
| A11 **P1** | Annual plan | Publish the true 12-meeting plan, with reduced/missing/deferred items and 8.2 landing; June final contingency | 1,080 actual scheduled minutes; each required topic has evidence or a documented gap |
| A12 **P1 at every release** | Student handouts and export | Actual visual QA for Hebrew, mixed direction, print and screen sizes; regenerate only revised artifacts | No mirrored code/punctuation or clipped questions; explicit export revision and source SHA |
| A13 **P2** | Older decks / retrieval | Correct early function invocation, pen-state answer, geometry wording, actual coordinate coverage, `char` references, installation alternatives | Corrected examples and explicit scope; no wholesale historical rewrite |

## 11. Release verification loop for the author

I recommend the following repeatable workflow, especially because several recent fixes to the deck skill have produced consistent *format* without fully syncing the associated teaching plan and assessments.

1. **Plan:** read the latest actual class log, authoritative focus and calendar. State one or two measurable core outcomes per meeting, assumed prior knowledge, minutes and exact mandatory worksheet question IDs. Keep optional tasks clearly separate. Preserve previously confirmed decisions unless explicitly approved to change them.
2. **Build:** edit the source lesson, slides, notes, lab, homework and answer key as a coherent package. If an assessment depends on that meeting, update its coverage record. No incidental new syntax without a deliberate earlier teaching step.
3. **Technical verification:** execute complete code and sample solutions; verify deterministic example outputs, comparison equality cases, negative step behavior, ties, negative extrema, zero count, definition/call and Turtle pen/position/heading. Provide test evidence, not a general declaration “all examples work.” Check marking totals and equivalent solutions.
4. **Pedagogical simulation:** review as a first-time student: predict which explanations are opaque, when too many concepts are introduced, and exactly what I can do independently at the end. Walk through the actual minute-by-minute plan, including transitions and feedback. Identify tasks that would overrun even with no new interruption.
5. **Alignment verification:** compare each exercise/assessment to taught constructs and focus. A lesson/practice/rehearsal should require the same conceptual skills without being an identical memorization problem. Check every prep-relevant focus row has actual instruction and independent evidence. Make open scope ambiguities visible to the teacher.
6. **Visual release:** render all changed worksheets/decks and assessment exports; inspect every page/slide at realistic size. Fix Hebrew RTL/LTR, clipped content, code, numbering and answers. Confirm the local path export carries the same revision; record changes clearly. Retest after material edits.
7. **Teacher decision:** present the review as a concise change log with P0 blockers, P1 improvements and any unresolved decisions (notably Turtle scope and actual exam duration/aids). Teacher can approve an alternate correction or choose a lower workload without lowering the required core. Record lessons actually delivered after the meeting and use evidence to revise the next release.

Minimum acceptance for a lesson release: **correct code and outcomes; coherent time budget; exact core tasks; answer keys aligned; no hidden prerequisites; verified Hebrew output; actual course-date revision**. These checks are stronger than simply requiring a fixed number of slides or questions.

## 12. Questions for teacher confirmation

1. What evidence do we have from the 27 December frontal `if`/`else` lesson and subsequent practice, separately for G7/G8? Did students independently complete 4.3's required lab, or only see examples? Use P4's retrieval to find out rather than assume.
2. Was 2.4 coordinates/exam notation actually taught or only authored? Is it permitted to check basic coordinate/heading skills in the next mixed lab/rehearsal (recommended)?
3. The focus PDF flags Turtle *teaching approaches* with red text, while the teacher confirmed combined problems for exam prep. Do we have official clarification of the difference? Keep the integration activities regardless, but finalize mock scope labels accordingly.
4. What is the official exam duration, permitted reference material and expected submission format (paper/computer)? Validate the two 45-minute rehearsals as formative practice; if a full-length rehearsal is warranted and feasible, fit it into the current plan by replacing—not adding—practice. Preserve 14 March as calm final consolidation.
5. Is the final revised 12-Sunday calendar fixed, including 20 June? If no additional meetings are possible, approve the specific reduced post-exam depth and identify which official annual objectives require a recovery plan instead of asserting full original coverage.
6. Are the formative labs graded as all five compulsory questions or as core plus enrichment? I recommend the latter and explicit scoring. Does each student have reliable practice access between meetings? Do not base readiness on assumed homework completion.

## 13. Final recommendation

Proceed with the current overall strategy. **Do not rebuild the course from scratch.** Its major conceptual organization—Turtle as concrete entry, variables and expressions, control flow, algorithm patterns, then functions and broader post-exam topics—is pedagogically reasonable. The next most valuable work is not another large set of slides: it is resolving technical inaccuracies, making the five-question materials teachable inside the real calendar, assessing independent programming rather than predominantly tracing, and connecting Turtle across ordinary programming lessons. The schedule and tests must share the same truth about what was taught and what is examinable. Then the course can be both engaging for the middle-school learners and a defensible preparation for the March exam.

---

**Source and verification trail:** pinned GitHub revision above; `docs/ministry-source/focus-python-a-tashpaz-he.pdf` (both pages, including actual red-text metadata); `docs/ministry-source/python-a.pdf`; `docs/ministry-program/{audit-summary,traceability,deck-sheet-backlog}.md`; `course-map.md`; `class-progress.md`; `docs/annual-strategy.md`; `docs/plan-to-mafmar-2027-03-15.md`; individual lesson/teacher/assessment assets under `units/u0-environment-setup`, `u1-introduction-python`, `u2-turtle-graphics`, `u3-variables-io-arithmetic`, `u4-conditional-execution`, `u5-loops`, `u6-strings`, `u7-algorithmic-problems`, `u8-functions-parameters`, `u9-event-driven-programming`. For exact lesson-specific references see §5–8. The timing proposals, priorities and possible replacement questions are professional recommendations rather than teacher-approved edits. Scope is the repository snapshot, not a verified byte-for-byte review of the local exported directory; actual school runtime and visual rendering remain to be checked as described.
