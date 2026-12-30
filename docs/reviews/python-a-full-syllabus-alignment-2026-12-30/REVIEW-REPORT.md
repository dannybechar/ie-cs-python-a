# Python-A — Full annual syllabus alignment and end-of-year test readiness

**Date:** 30 December 2026  
**Prepared for:** Danny Bechar, Grades 7 and 8, and the Python-A materials author  
**Repository revision reviewed:** [`85cfacac3a52a983df0393baa20495c5cec57514`](https://github.com/dannybechar/ie-cs-python-a/tree/85cfacac3a52a983df0393baa20495c5cec57514), `main` of `dannybechar/ie-cs-python-a`.

**Important requirement from the teacher:** The March MAFMAR focus (מיקוד) is only the scope of the national examination on 15 March 2027. It is **not a reduced annual syllabus**. The end-of-year school test will cover the **entire Python-A syllabus**. Every official annual objective needs a planned teaching opportunity, appropriate practice, evidence of student learning, and a place in the annual assessment coverage map. An objective omitted from the March exam must still be taught by the end of the year.

This audit supersedes the annual-coverage assumptions of my preceding course-plan review; it complements, rather than repeats, its pre-March technical and pedagogical findings. The repository is newer: all 16 scheduled post-exam lesson packages have since been generated, and many immediate technical corrections were applied. This is a read-only audit; no existing course material or GitHub file was changed. The local directory `/home/danb/Downloads/2027_IE_ME/python-a` is still not accessible to my environment, so the verified source is the repository revision above, not necessarily byte-identical local exports.

## 1. Executive finding

**All nine official chapters have substantial materials; no entire chapter is absent. But completion of the annual syllabus is not yet guaranteed.** Some official skills are mentioned only in a teacher note, deferred to an unspecified date, assigned to an optional task, or taught in an alternative form without a required equivalent exercise. One full-year test, and time for it, are missing from the current schedule. The built-files counter cannot be used as an annual-coverage counter.

The high-priority corrections are:

| ID | Required annual coverage gap | Current evidence | What needs to change |
|---|---|---|---|
| G1 | Calculations using the `math` library (Ch.3 objective 4, official PDF p.8) | Explicit teacher decision to defer the formula-sheet tour; no required `math` calculation in the current 3.1/3.2 lab/deck | Schedule a 10–15-minute teaching-and-practice addendum; at minimum actual input → `math.sqrt` → output. A reference-sheet tour alone is insufficient. |
| G2 | Explicit `str.isnumeric()` (Ch.6 objective 7, p.13) | 6.4 student slides/lab/HW use `isdigit()` instead; teacher notes and lesson brief mention `isnumeric` | Teach and use the actual named method. Explain ordinary digits give the same result but the methods are not universally interchangeable. |
| G3 | `turtle.write()` string integration (Ch.6 teaching guidance, p.13) | 6.4 slide 11 and lab Q5 explicitly optional/homework because "not in exam" | Make one small in-class required task; this is annual syllabus material even when not in March focus. |
| G4 | Turtle with variables, conditions, finite loops, conditional loops and nested loops (Ch.3–5) | 3.1 legacy task exists; condition/finite-loop transfer reserved for P10/P11; `while`/nested Turtle not secured in required student work | Place concrete, executable micro-tasks in actual lessons. Verify 3.1 was delivered before marking it complete; add `while` drawing and required nested-loop drawing. |
| G5 | Build a Boolean expression from a supplied truth table (Ch.4 objective 4) | Teacher 4.2 notes contain two-way task, but new deck/lab/HW chiefly evaluate expressions from conditions/data | Put one explicit reverse-direction truth-table question into core practice and annual assessment pool; verify actual 4.2 completion. |
| G6 | Select algorithm pattern from an unlabeled problem (Ch.7 objective 3) and explain loop correctness (Ch.5 objective 4) | Patterns and termination taught; many lab stems name the pattern, and 7 pattern-ID checkpoint was dropped historically | Add mixed diagnosis/selection and short explanations; require at least one independently designed solution. |
| G7 | No-parameter Turtle functions, with parameterized functions and `global` applied (Ch.8) | 8.2 has no post-exam slot/draft package, but 8.1's new slide 8 and lab Q5 do cover the basic Turtle/no-parameter building-block idea; 8.3 lab Q3 and 8.4 lab Q3/Q5 cover parameter and global applications | Assign 8.1 Q5 (or a simpler 8.2 house/building-block task) as **required**, recover remaining 8.2 objectives in 16/23 May. Do not count the P9 text-only rescue as full 8.2. |
| G8 | Screen and Turtle creation, position / heading / pen (Ch.2) | 2.4 has a complete coordinates/object-style teaching package; 9.2 lab Q4 offers object-style rewrite; but teaching log only clearly lists 2.1–2.3 | Check both classes and schedule actual hands-on/paper evidence; define/create `Screen()` and `Turtle()`, not just recognize their syntax. |
| G9 | Mouse-on-object, mouse-on-screen, keyboard and animation/timed waiting (Ch.9) | 9.1–9.6 built; 9.5 teaches `ontimer` as an appropriate nonblocking waiting mechanism; compressed event sessions and final-day risk threaten actual practice | Protect all four families as core, including timers. Require one program using event registration and callback; one timer exercise; then an integrative game. |
| G10 | Whole-year exam + revision slot | Repository has Q1–Q3, T1/T2, R1/R2 for pre-March scope and a 9.6 game checkpoint. No separately identified cumulative annual test/date/blueprint in current map | Reserve a real final assessment slot, build the blueprint now, and plan whole-year retrieval after March. The 9.6 game is not an entire-syllabus exam. |

The missing pieces are small in syntax but significant in curriculum compliance. I recommend **adding or promoting required micro-tasks in existing sessions instead of building several large new decks**. The larger problem is ensuring sufficient class time: 12 post-exam meetings already carry 16 lesson packages, before accommodating the new end-of-year school exam requirement. Resolve that time conflict explicitly.

## 2. Source of truth and audit method

### 2.1 Which syllabus is being matched?

Primary authority: [`docs/ministry-source/python-a.pdf`](https://github.com/dannybechar/ie-cs-python-a/blob/85cfacac3a52a983df0393baa20495c5cec57514/docs/ministry-source/python-a.pdf), Hebrew Ministry curriculum **תכנית לימודים במקצוע מדעי המחשב לחטיבת הביניים — אלגוריתמיקה באמצעות שפת Python, חלק א׳**. I read both the overview (printed pp.3–5) and the detailed chapters and numbered performance objectives (pp.6–19). The detailed chapter prose matters: e.g. `math` appears in a detailed objective, and animation/timed waiting is in Chapter 9 guidance and hour table, despite abbreviated overview rows.

Secondary: the repo's Ministry Classroom program alignment (`docs/ministry-program/README.md`, `traceability.md`, `audit-summary.md`), including teacher-approved deviations. The Classroom materials help interpret the PDF and choose teaching examples; they do not remove a PDF objective from the annual requirement. I preserve the teacher's approved `elif`, `not`, `+=`, return-lite and module-style Turtle decisions, but recommend making their teaching/assessment treatment explicit. The exact scope of any additions beyond the official PDF core is a teacher decision, not something to invent.

March-only source: `docs/ministry-source/focus-python-a-tashpaz-he.pdf`. Its red exclusions are **not** annual exclusions. In particular, strings, conditional loops, nested loops, random numbers, parameterized functions, scope/global, event-driven programming and their required Turtle applications remain part of the year. `not` is present in the Classroom program and already taught, so retain it in year-end assessment preparation. It may be excluded from the focus score for the March mock only (or separately labeled broader-course diagnostic).

### 2.2 Verified inventory

The pinned snapshot includes 33 current `slides-draft-he.html` lesson decks (493 slide sections), 33 lab DOCX, 33 homework DOCX, and 33 corresponding lab keys + 33 homework keys, including 16 new post-exam packages. The lab/HW counts are five and three numbered questions per sheet respectively; question structure, deck text and targeted keys/notes were read. The earlier repository snapshot contained 17 of those packages; I refreshed the changed/new assets via the GitHub comparison, inspected actual post-exam files and reconciled with the detailed PDF, not solely with the repo's pre-existing self-assessment. The count includes school setup, coordinates addendum and pre-exam no-parameter rescue; it **does not** mean 33 available 90-minute meetings. The older 8.2 lesson brief and notes/reference exist, but no current draft deck + lab/HW package or dedicated scheduled slot for 8.2 was found in this reviewed set.

The count of official numbered **performance objectives** is 49 (7+7+4+4+9+7+5+3+3). Additional overview concepts and teaching/assessment requirements are checked separately below to avoid missing implicit required content. No fabricated PDF/Word render or classroom trial is claimed; static documents cannot establish what was actually learned. The March rehearsals are not used as evidence for excluded annual objectives. The official source is the version committed in the repo; this is not an independent verification that the Ministry has not issued a newer annual syllabus.

### 2.3 Status definitions

- **C — Covered in materials:** explicit teaching and suitable task/evidence in the package or scheduled exercise. This is a material status, not a claim of mastery. Future dates shown in §5 remain planned.
- **P — Partial / needs closure:** relevant concept exists but evidence is thin, missing from the current student package, optional, not delivered/allocated, or different from a specific official construct. The suggested closure is essential for reliable annual coverage.
- **G — Gap:** required skill lacks substantive required practice or a firm teaching slot in the current delivery; build/assign it. A teacher reference or deferred plan alone does not close it.

Lesson identifiers below are *repo* numbers (`5.3` = unit 5 lesson 3); official performance IDs are shown as `O5-06` to avoid confusing the two. D = deck, L = current lab question, H = current homework question, N = teacher notes or lesson brief. A separate G7/G8 column in the operational tracking file must ultimately record delivered and independently demonstrated evidence, not assumed from this audit.

## 3. Complete official performance-objective matrix (49 rows)

### Chapter 1 — Introduction to algorithmics / Python 3 (מבוא לאלגוריתמיקה), p.6, 2 academic hours

| Official ID | Official objective (English paraphrase) | Evidence in current course | Status / required action |
|---|---|---|---|
| O1-01 | Install working environment | 0.1 D installation directions; EnvironmentCheck and L1 | C: provide school alternative where home installation unavailable |
| O1-02 | Start/use environment | 0.1 D run/check, L1–2 Python vs Thonny | C |
| O1-03 | Open new project/file | 0.1 D workflow, 1.1 independent programs | C |
| O1-04 | Save and document a file | 0.1 L3–5 file convention/save; 1.1 L2 comments | C |
| O1-05 | Open existing project | 0.1 D reopen/save and rerun, L5 | C: perform on computer, not just verbal recall |
| O1-06 | Define and invoke no-parameter, non-returning function | 1.1 D preview; P9 `8.0` D/L/H and 8.1 L1–4 actual calls | C: P9 independent call still scheduled; do not credit merely reading 1.1 |
| O1-07 | Convert basic verbal algorithm into working program | 1.1 countdown D/L1, L5 ordered output, later independent programs | C |

**Additional coverage:** simple/compound print and escape sequences (1.1 L1,3,4), naming convention/indentation/comments (0.1, 1.1, P9), friendly and intermediate diagnostic output (3.1 D). For annual assessment, IDE operations can be assessed with a practical checklist during the year rather than a large written syntax question. Retain an independent program based on a verbal specification.

### Chapter 2 — Motion and introduction to graphics (תנועה ומבוא לגרפיקה), p.7, 6 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O2-01 | Import Turtle library | 2.1 D anatomy and basic movement tasks | C |
| O2-02 | Explain purpose of documentation and document functions/algorithms | 2.1 D6 `#`; 2.2/2.3 geometry programs; P9 naming/comments | C: require a meaningful purpose comment on one Turtle function |
| O2-03 | Define graphic elements (window and cursor) | 2.4 D12 module/object bridge, L4–5 translation; 9.2 L4 creates `Screen()` and `Turtle()` | P: approved module-style teaching is valid, but the explicit object creation exercise must be delivered/practiced, not just read |
| O2-04 | Invoke movement functions with direction/angle/steps/properties | 2.1 D and L; 2.3 geometry; 2.4 relative and absolute positioning | C for materials; verify 2.4 actual delivery |
| O2-05 | Modify graphic elements: shape, pen size and properties | 2.2 D8–10 and matching lab/homework | C |
| O2-06 | Hide/show cursor, stamp and similar state behaviors | 2.2 D11 stamp and movement/pen questions, appearance tasks | C: test visibility and pen state separately |
| O2-07 | Write simple code of up to eight sequential instructions | 2.1 square/triangle, 2.3 debug and draw | C |

**Additional coverage:** screen position and current heading, retrieving vs updating properties, pen up/down, color/fill, relative and absolute movement. The 2.4 coordinates/notation deck and lab are real, but the class log lists the delivered 2.1–2.3 and tests, not a definite delivered 2.4. Verify independently; use a short diagnostic, not necessarily a new 90-minute lesson. Keep course's module-style examples and the approved bridge to actual `wn = turtle.Screen(); pen = turtle.Turtle()`/`mainloop()` notation (D3/D5).

### Chapter 3 — Variables, input/output and calculations (משתנים קלט/פלט וחישובים), p.8, 4 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O3-01 | Basic program with at least one variable without calculation | 3.1 D reassignment, L1–2 card/city | C |
| O3-02 | Input a value into a variable and display it | 3.1 D `input`; 3.2 D actual input teaching; 3.1 H1 simple input/output | C: use actual 22/29 Nov history, not 3.1 artifact date |
| O3-03 | Choose suitable type, initialize and assign | 3.1 D four types, L3–5 type/assignment/conversion, Q1 | C: no distinct `char` type in Python; past grades preserved |
| O3-04 | Perform basic calculations on input values using the `math` library | 3.2 D/L strong arithmetic (`+ - * / ** // %`); N explicitly postpones `math`; setup warns against file `math.py` but doesn't teach calculations | **G:** choose at least one actual basic `math` computation (e.g. `math.sqrt`) with input and output; mandatory practice and annual question; basic arithmetic alone does not fulfill this explicitly worded objective |

**Additional coverage:** input conversion, simple arithmetic, precedence, integer division/remainder, trace tables and intermediate output represented in 3.1/3.2, lab and Q1. **Variables with Turtle** is in overview p.3: 3.1 original brief Task 3/teacher notes uses `side` to draw a square, but the revised 3.1 lab and deck do not include that task, and the actual first meeting did not teach `input`. Verify whether square with variable (even without input) was completed; ensure an in-class transfer task later. Do not claim the entire Ch.3 covered solely because class-progress says "Unit 3 in full."

### Chapter 4 — Conditional execution (ביצוע מותנה), p.10, 6 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O4-01 | Write simplest `if/else` program | 4.3 D and lab, P4 retrieval | C: 4.3 was frontal; verify independent writing |
| O4-02 | One-level nesting, Boolean AND/OR | 4.2 D/L1–5; 4.4 D nesting and lab Q1/Q4 | C, P4 scheduled |
| O4-03 | Distinguish Boolean operator precedence | 4.2 D14–15 plus compound expressions; 4.4 D18 | C: include mixed `not`/`and`/`or` and explicit parentheses for annual scope |
| O4-04 | Write truth table from condition **and** derive a condition from a truth table | 4.2 D6/D8 tables and worked evaluations; N §7 Task 3 specifies both directions; current 4.2 L/H ask scenario→Boolean expressions, not explicit reverse table | P: verify the original two-way task was actually done, add independent table→expression as required short question; annual exam sample includes both directions |

**Additional coverage:** all comparison operators, equality boundaries and input validity (4.1 D, 4.3 D13), multi-branch `elif` (4.4 D12–16), `not` (4.2 L3/H3; appropriate annual content). Turtle + conditions (p.4 overview, p.10 teaching guidance) is not an optional annual extension. Currently P10 station and P11 practice represent recovery, not earlier mastered instruction. Provide one actual conditional drawing or pen-color program before year-end (see G4). Almanac: red focus markings affect March only.

### Chapter 5 — Repetition (ביצוע חוזר), pp.11–12, 8 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O5-01 | Recognize problems requiring repetition | 5.1 D repeated output; 5.3 D2 unknown password attempts; 5.4 D2 grid | C |
| O5-02 | Distinguish known length from conditional repetition | 5.3 D12 and exit D15, 5.4 recap | C: future practice after March |
| O5-03 | Explain need for terminating condition in `while` | 5.3 D5–10, D15 | C |
| O5-04 | Explain correctness of a loop-based algorithm in own words | 5.3 traces and infinite-loop explanations; labs primarily write/run with expected result | P: in addition to predicting output require "why it finishes and why it produces the required result," in plain Hebrew; no formal proof syntax |
| O5-05 | Write known-length loop | 5.1 lab/HW, 5.2 step lab/HW | C: P5 delivers basic step only; recover remaining practice |
| O5-06 | Write conditional loop | 5.3 L1 countdown, L2 validity, L3 sentinel; H | C: scheduled 21 Mar |
| O5-07 | Explain difference between finite-length and conditional loops | 5.3 D12/D15 | C: ask when either could solve same problem and why one is clearer |
| O5-08 | Write `while` with termination dependent on variable | 5.3 L1–4 and H | C |
| O5-09 | Trace nested-loop program | 5.4 D6–8 and exit D12, L1–3 grid/table trace | C: add varied/dependent inner bounds; avoid saying product always applies (only constant inner count) |

**Additional coverage:** `range(n)` and `range(start,stop,step)` including descending, exact number of iterations, loop variable, pseudocode, infinite loops, preconditions/termination/postconditions and Turtle drawing. 5.1 and 5.2 decks explicitly teach `range`; all three Turtle loop families are named in p.11 teaching guidance. Finite polygon/spiral/star exists in 5.2, but the pre-March meeting parks most; 5.3 `while` lab is entirely text/numeric; 5.4's Turtle flower is explicitly optional take-home in N, and absent from current lab. Make a simple `while` square and a nested two-loop rotated shape **required**. Keep Boom7, star/spiral, `end=` and digit processing as examples/transfer; not all specific examples are independent Ministry objectives, but the loop/graphics principles must be learned. The nested loop is required annually, not just a candidate post-exam enrichment.

### Chapter 6 — Strings (מחרוזות), pp.13–14, 8 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O6-01 | Assign strings to variables | 3.1, 6.1 D5, tasks | C |
| O6-02 | Concatenation `+` | 6.2 D5/6 and L1 | C |
| O6-03 | Replication `*` | 6.2 D8 and L2 | C |
| O6-04 | Membership `in` | 6.2 D9–10 and L3–5 incl. `not in` | C |
| O6-05 | Index vs character value; `len` | 6.1 D6–13, lab/HW; empty and negative-index handling | C |
| O6-06 | Slice using start, end and step | 6.3 D5–14, L1–5 incl. step/reversal | C **materials**, but May 2 merge cannot retain original 90-min 6.3 plus 6.4; allocate time now |
| O6-07 | Key named string operations (see checklist below) | 6.4 D5–10, L/H; exact official `isnumeric` omitted in current student deck/lab | **P:** add required exact method `isnumeric`; keep `isdigit` as an extra supported comparison, not a replacement |

**Method-by-method check (official p.13):**

| Required method / feature | Teaching/practice evidence | Result |
|---|---|---|
| `find` | 6.4 D7–8, L2 (start offset) | covered |
| `upper`, `lower` | 6.4 D5–6, L1 | covered |
| `count` | 6.4 D7–8, L1 (case-insensitive) | covered |
| `startswith`, `endswith` | 6.4 D9–10, H file checks | covered |
| `isalpha` | 6.4 D9, L3/H | covered |
| `isnumeric` | 6.4 N and old brief name it, but D9 + L3/H use `isdigit` | partial — add literal `isnumeric()` in mandatory student task |
| `replace` | 6.4 D9–10, L4 | covered |
| `len`, empty string, indexing | 6.1 D5–11 and L, 6.2 L4 empty accumulator | covered |
| `turtle.write()` | 6.4 D11/L5 labelled optional/home extension because not in focus | **G for delivery** — promote short task to required (draw/display string result) |

Python demonstration that verifies the method distinction: `'2'.isnumeric()` and `'2'.isdigit()` both return `True`, `''.isnumeric()` is `False`, while `'½'.isnumeric()` is `True` and `'½'.isdigit()` is `False`. The Unicode case is a teacher note, not a new unit requirement; ordinary input examples suffice for students. Do not imply equal semantics. The Ministry Classroom terminology may favor `isdigit`, but the annual PDF names `isnumeric` explicitly. Teach the exact method in 2–3 minutes and practice on an actual input string. `index`, optional method parameters, negative indexes, character iteration and `return`-style examples are useful extensions when prerequisites are met; don't prioritize them ahead of the official named methods.

The full list above must be retained even if 6.3/6.4 split is compressed. The alternative is moving part of the methods to April 11 practice (after strings operators), which does not require slicing to introduce `lower`, `upper`, `in`, `count` and `isnumeric`. That reduces the May 2 load rather than sacrificing required methods.

### Chapter 7 — Algorithmic problems (בעיות אלגוריתמיות), p.15, 6 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O7-01 | Program using accumulation/counting patterns | 7.1 counter L, 7.2 donation/filter and sum/average lab | C |
| O7-02 | Generate and use a random number | 7.3 D5–8, L1–3 | C, May 9 |
| O7-03 | Identify count, sum, min or max pattern from description | 7.1 planning and 7.2 comparison D, 7.3 D16 identifies counter; most worksheet prompts name expected pattern; repo traceability notes pattern-ID checkpoint dropped | P: add an unlabeled four-way pattern selection and one write, include average as transfer, choose initial variable/updates without being told the pattern |
| O7-04 | Repeat with accumulating/counting operation | 7.1 L group counts, 7.2 L donation; 5.3 L3 sentinel; 7.3 L2 dice | C |
| O7-05 | Repetition finds minimum/maximum | 7.2 D11–12, lab min/max, keys | C: explicitly model minimum as well as maximum; test all-negative, all-positive and one value |

**Additional coverage:** randomness plus Turtle, not just printing dice: 7.3 D random walk and L4 `random_path()` include counter and accumulated distances. This is direct evidence for the missing annual integration: protect L4 as a core required task. Do not defer it again because it is absent from March focus. Recover deferred string-counter and while-donation variants in 6.2 / 5.3, respectively; these are natural transfer and serve annual review. Note that `for value in values` from Q3 needs defined data or a taught construction; use `range` plus `input` before students learn collection/iteration alternatives.

### Chapter 8 — Functions with parameters (פונקציות עם פרמטרים), p.17, 8 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O8-01 | Define/call no-parameter non-returning function | P9 L00 materials; 8.1 D, L1–5 and older 8.2 brief/notes | C; 8.2 practical Turtle portion currently has no separate slot; select 8.1 Q5 as mandatory or substitute equivalent 8.2 task |
| O8-02 | Define/call parameterized non-returning function | 8.3 D5–10, L1–3 (including actual Turtle triangle sizes) | C, May 16; protect writing with 1 and 2 parameters over optional return depth |
| O8-03 | Distinguish inside/outside variable scope | 8.4 D5–9, L1/L2, L4–5 global plus parameter | C, May 23; require reasoning on read vs assignment and local/global values |

**Additional coverage:** need and motivation for modularity (8.1 D `main` and building blocks), reuse and documentation, input inside no-parameter functions versus argument passing, scope, `global`, and actual Turtle functions with/without parameters and `global` (p.17 guidance). 8.1 D8 and L5 already provide real no-parameter Turtle decomposition; 8.3 L3 and 8.4 L3/L5 show actual parameter/global graphic use. The missing 8.2 package is therefore **not an entirely missing objective**; the planned instruction must explicitly allocate it and verify that the coalesced 8.1/8.3 meeting actually gives students this practice. Add one small repeated shape in P9 or review and a parameter/global shape in 8.4. The `main()` convention is useful, not magic and not an official language keyword; always call it when required.

**Return policy:** The PDF requires non-returning functions (with and without parameters). The ministry Classroom program and teacher-approved D2 add return-lite, which is reasonable for transfer, but maintain the distinction. Current 8.3 lab Q4/Q5 are practical mandatory return-value questions worth 45/100 together, while 8.4 notes say no return in practical checkpoint and some guidance describes it as paper/oral only. Clarify which interpretation the teacher wants: 8.3 return-lite exercises may remain for approved broader learning, but ensure annual marking explicitly covers the official non-returning functions first. Keep practical annual core non-returning; if `return` is in the teacher's full-year scope, publish it as supplemental assessed content, not a substitute for core practice. Avoid increasing return depth simply to fill a worksheet.

### Chapter 9 — Event-driven programming (תכנות מונחה אירועים), pp.18–19, 12 academic hours

| Official ID | Objective | Evidence | Status / action |
|---|---|---|---|
| O9-01 | Implement mouse click on Turtle character | 9.1 D8, 9.2 D/L1–5 including object-style rewrite Q4 | C; planned 30 May, first actual click needed |
| O9-02 | Implement mouse click on screen | 9.3 D, labs/HW `onscreenclick`/coordinate target, 9.6 L2/L5 | C; planned 6 Jun |
| O9-03 | Implement keyboard events | 9.4 D, lab/HW using `listen` and `onkey`, 9.6 L1/L4/L5 | C; planned 6 Jun |

**Additional mandatory guidance:** event/listener/response, registering handlers (`onclick`, screen click, `onkey`, `listen`), waiting and animation/timer. The summary table on p.19 allocates two practical hours for animation and p.18 names a waiting action `wait`. Current 9.5 uses `turtle.ontimer` to schedule repeated actions without blocking the event loop, an appropriate concrete realization because `turtle` has no standard `wait()` function. Teach delay vs blocking, in milliseconds, registering a callback name (no parentheses) and animation via small repeated changes, then practice. This is **annual core** even if no March question or Classroom example uses timer. Do not trim it out to make room for final test. 9.6 lab demonstrates combined mouse/keyboard/timer and score; it is a capstone for Unit 9, not cumulative evidence of all nine chapters. Screen click and Turtle-character click are distinct registration skills; practice both, not one as an optional extra.

## 4. Cross-chapter completion checklist and exact authoring requests

The matrix classifies **43 of the 49 numbered performance objectives as substantively represented in materials, five partial and one gap** under the definitions above. Do not report that as an annual syllabus completion percentage: the official curriculum has additional teaching and assessment content outside the numbered objectives, including several of the most important gaps. It also does not tell us whether G7 or G8 have learned an objective. The following register includes those additional requirements and is the operational backlog.

| ID | Exact action in the source materials | Verify before marking complete | Suggested timing |
|---|---|---|---|
| G1 | 3.2 addendum: teach `import math`, a simple calculation using keyboard input, assign result and print. Acknowledge original teacher decision to defer rather than overwrite 3.2 history. Add an actual independent question and key; reference sheet is supporting material. | E.g. input 81 → `math.sqrt(81)` → 9.0, input 2 → approx 1.414, input 0 → 0.0. State nonnegative domain; no exception handling prerequisite. Explain `abs`, `min`, `max` if wanted as built-ins, **not** `math.abs` etc. | Jan/Feb cumulative-review substitution if teacher confirms relevant in March; otherwise late March or April retrieval. A March exclusion is not a reason to leave unscheduled. |
| G2 | 6.4 D9: show `.isnumeric()` alongside `isdigit`; L3 use `isnumeric` for the required numeric-string check (and require length 6 where stated). H3 or corresponding homework/key align. | `"123"`, `"A12"`, `""` and optionally `"½"` produce correct results; six-character code test incl. wrong length. Avoid suggesting any Unicode numeric character can always be converted by `int`. | 11 Apr introductory string methods; reinforce May 2 |
| G3 | 6.4 D11 + L5: remove annual optional label; make a 4–5-minute required `turtle.write()` task after computing a string result (e.g. uppercase user's word), not just copying constant `Done`. | Student runs code that displays dynamic processed text. Import, `write`, controlled cursor visibility; no advanced fonts necessary. | 2 May (or 11 Apr) |
| G4a | Check 3.1 original Turtle-square task, then complete if missed. | Variable-driven `forward(side)` on 4 edges, at least two valid sizes, explain new value. | P4/P5 retrieval or P11; if skipped, 21 Mar retrieval |
| G4b | 4.4/P10/P11 conditional drawing and 5.2 finite repeat drawing. Make an actual runnable required task using known Turtle. | Predict boundary and branch; loop draws expected figure. Do not count comments/ellipsis as drawing. | P4/P5/P11, then annual retrieval |
| G4c | 5.3 add one simple `while` drawing under variable termination; 5.4 replace optional flower with one required small repeated-shape task; retain harder flower as extension. | `while`: 4 sides / right state, condition False at end; nested: outer repeat and inner four edges, count of sides (e.g. 3 × 4 = 12) plus actual drawing. | 21 Mar / 28 Mar |
| G5 | 4.2 add/update student prompt, answer and annual bank: given truth table with output true for only A=True and B=False, build a Boolean expression; another condition → table. | A valid `A and not B` or equivalent with all four rows; student must form expression, not only copy it. | Short retrieval after March (before if approved for broader-course, not necessarily focus score) |
| G6 | 5.3/5.4 require reasoning about termination and result; 7.3 add unlabeled tasks (how many/total/highest/lowest). | Student explains condition/update and why final variable equals intended quantity; identifies pattern(s) unaided. | 21/28 Mar, 9 May; repeat in annual bank |
| G7 | 8.1+8.3 merged notes specifically name 8.1 L5 or an 8.2 mini-task; 8.4 L5 parameter+global figure as required. Align return-lite extra/scoring policy. | Define and call actual function; distinguish input inside vs argument from outside; use first-value pattern/`global` where required; actual drawing. | P9 retrieval, 16/23 May |
| G8 | 2.4 addendum/9.2 L4 object-style task and diagnostic for coordinates/pen. | Both grades show `Screen()` and `Turtle()` creation (not just translation), movement with known start/heading, and pen up/down. | P11 or P12 diagnostic; complete by 30 May |
| G9 | 9.1–9.6 core map: distinct character click + screen click + keyboard + timer. Ensure actual time for a working callback per family and concrete timer; use one shared evolutionary project. | Student registers handler without immediate call, correct signature, calls `listen`, waits/uses timer without blocking, verifies state; integrative program. | 30 May, 6/13 Jun, earlier if final-test date forces it |
| G10 | Add `docs/plan-to-year-end-test-2027.md` (suggested file name), full-year objective map, dated exam release and annual revision schedule. | All 9 chapters in test specification; all 49 objectives + additional concepts tracked, and end-of-year assessment date/format/time reserved. Removed-from-March items not removed from annual bank. | Decide now; build question pool continuously |

These actions need little new slide material. They need **stronger required tasks**, appropriately integrated and time-budgeted. For example, actual `math` practice should fit a small addendum, not a new unit. Likewise, changing `isdigit` to `isnumeric` in one task meets an explicitly named objective without extending the methods lesson. Reuse current materials where possible rather than building everything again.

### 4.1 Suggested tiny, runnable core examples (author may improve these)

Use only already-taught constructs at the chosen date. These are illustrative, not mandatory code templates for students to memorize. Teach/trace one and ask the student to implement an equivalent new task unaided.

**Ch.3 math + input (10 minutes including a new independent question):**

```python
import math

number = float(input("Nonnegative number: "))
answer = math.sqrt(number)
print("Square root:", answer)
```

**Ch.5 conditional repetition with Turtle (one small task):** predict turns and final heading, then write a version drawing a different regular shape.

```python
import turtle

sides = 0
while sides < 4:
    turtle.forward(50)
    turtle.left(90)
    sides += 1

turtle.done()
```

**Ch.5 nested graphic loops:** model two or three rotated squares. Ask students why the inner loop runs fully per outer step; if outer count or inner count changes, predict forward-command count. (When inner count depends on outer value, do not teach simple multiplication as a universal rule.)

```python
import turtle

for shape in range(3):
    for side in range(4):
        turtle.forward(50)
        turtle.left(90)
    turtle.left(120)

turtle.done()
```

**Ch.6 exact method and Turtle writing:** one small program combining operations already taught. Students should be able to choose both the method and the drawing action independently.

```python
import turtle

text = input("Enter text: ")
print(text.isnumeric())
turtle.hideturtle()
turtle.write(text.upper())
turtle.done()
```

**Ch.8 Turtle functions and scope:** the current 8.1, 8.3 and 8.4 lab questions provide sufficient raw material. Prefer one evolving exercise (draw, call twice, then pass side size, then count completed shapes) over requiring conversion to three independent complete projects in the merged lesson. Ask what local `size` means and which global counter is updated.

**Ch.9 event timing:** use a minimal recurring event handler with a condition. Show first that registration supplies the callback name, not `tick()`. Decide when countdown begins and when the first decrement occurs; specify first scheduled tick after one second if exactly N seconds is assessed. Build more complex game state only after the timer is understood.

### 4.2 Technical correctness risks in newly built post-March materials

This is targeted validation where ambiguity affects a syllabus objective; it is not a full second technical review of every new slide. Fix these before using the implicated tasks as assessment evidence.

- **Nested-loop summary (5.4 slide 11):** states number of runs = outer × inner. That holds when the inner count is constant. The very same lab has stairs/number triangle with variable inner count (1+2+…+n); explicitly scope the claim. Slide 10 supplies `scores[student]` without a defined collection, before formal strings lesson and without lists in the course. Give `score = int(input(...))` per iteration or clearly label the fragment/initial data. `5.4` L1 uses `end=""`; 5.2 parked this instruction pre-March. Recap it before requiring it.
- **While correctness (5.3 slide 10):** say that the updated input must be valid eventually for the loop to terminate. Merely updating the value is necessary in that example but cannot guarantee termination if the user supplies invalid input indefinitely.
- **String numeric checks (6.4 lab Q3 and homework Q3):** if a code must have exactly six/five characters, specify valid length as input constraint or test `len` along with slices and the required method. Include the wrong-length case. The projection and key must agree on the exact characters.
- **9.5 stop/restart invariant:** the lab Q4 key schedules a pending `move`, then a quick stop→restart can start a second chain before the old callback runs; `move` also moves once before testing `running`. A simple flag alone does not guarantee a single live timer chain during a rapid stop-start sequence. For novice core, use one permanent timer chain that checks `running` before moving, schedules one next tick regardless, and only toggles movement state on start/stop; or separately teach a pending flag and verify it. Test two rapid restarts and stopping before a pending tick. Do not reward a broken canonical solution as correct.
- **9.5 asymmetric bounds homework Q2:** key moves 8 then checks strictly past -100/300. From x=0 the first right overshoot is 304, violating "does not exit either boundary." Correct by clamping or explicitly allowing one-step overshoot and explaining it. For basic exercise use steps dividing reachable distance exactly and `>=`/`<=` if boundary crossing isn't part of the goal.
- **9.6 countdown / game:** Q3 key calls the decrementing `countdown()` immediately; 0 appears at nine seconds and the end text at ten, not quite the described behavior of scheduling only while the remaining time is positive. Q4 similar first decrement is immediate. If assessment specifies a full N seconds, schedule the initial tick with `ontimer(..., 1000)` and do not schedule extra ticks after zero; otherwise clearly define the start convention and expected trace. Q5 says 20 pixels "or less" but gives and scores `< 20`; decide inclusive `<=20` versus strict `<20`. Test exactly 20. This preserves a meaningful boundary/logic objective, rather than penalizing students for contradictory instructions.
- **Turtle event worksheet execution format:** many instructions ask students to put all independent programs in one file, but `turtle.done()`/`mainloop()` and repeating timers block or persist across tasks. Make each event program a separate file or require an explicit controlled selection per run without introducing an untaught launcher. Don't make five event-loop programs execute sequentially in one run; exercise and key should state the actual intended run procedure.

For the cited logic, a source reading and small pure-Python behavior checks establish the issues (including numeric-method semantics). Actual Turtle runtime, event order on the school environment, and student-visible Hebrew rendering must be verified before release. The recommendations are authoring corrections, not changes already made.

## 5. Calendar reconciliation for full-year coverage

### 5.1 Official hour allocation versus actual school calendar

| Chapter | Official academic hours | Minutes (45 min/hour) | Principal current lesson packages |
|---|---:|---:|---|
| 1 | 2 | 90 | 0.1 setup (outside nominal budget), 1.1, P9 recap |
| 2 | 6 | 270 | 2.1–2.3; 2.4 addendum |
| 3 | 4 | 180 | 3.1–3.2, later review; missing math addendum |
| 4 | 6 | 270 | 4.1–4.4 |
| 5 | 8 | 360 | 5.1–5.4 |
| 6 | 8 | 360 | 6.1–6.4 |
| 7 | 6 | 270 | 7.1–7.3 |
| 8 | 8 | 360 | 8.0 rescue, 8.1–8.4 |
| 9 | 12 | 540 | 9.1–9.6 |
| **Total** | **60 (16 theory + 44 practical)** | **2,700 (720 T + 1,980 P)** | Official nominal allocations, not delivered minutes |

The course map's `30/30 meetings built` describes the nominal structure. It does not account for actual delivery, merged/truncated sessions, 8.2's missing slot, final assessments or which lab questions were completed. Official 44 of 60 hours practical means supervised practice matters. Keep separate ledgers: nominal curriculum hours, actual scheduled teaching, actual delivery by grade, independent practice, assessment and gaps. Do not silently count the same P9 lesson toward all of 8.1 and 8.2 or count one 90-minute date as the full two nominal 90-minute lessons.

The current latest plan has 16 post-March lesson packages compressed into 12 Sundays (1,080 minutes instead of 1,440: **360-minute shortfall**). 20 June is recorded as the last calendar day before summer break and not guaranteed a normal lesson. Adding a 90-minute cumulative assessment using one of those 12 Sunday slots leaves 990 minutes of post-exam teaching/practice (unless a separate slot is secured), a **450-minute** shortfall against the original 16 × 90 lesson plan. A separate 60- or 90-minute test outside normal class is therefore the preferred option if feasible. The actual final-exam date and mark-submission deadlines must be confirmed with the teacher/school, not inferred from June 20.

### 5.2 Recommended annual completion plan — revised emphasis, not an authorized timetable change

Do not add new annual gaps by making post-exam topics optional. The table retains the teacher-approved date mapping where possible but changes *what is required* and how time is used. Review the gap closures already achievable pre-March (Turtle integration, coordinates, truth tables, variable-driven drawing; math if appropriate after confirming March scope). Anything not accomplished then must land in the specific post-March block.

| Date (2027) | Current plan | Essential annual teaching/practice and closure | Time budget (min) |
|---|---|---|---|
| 21 Mar | 5.3 `while` | Retrieval of range/step and math micro-addendum if not done; `while` model, termination, one sentinel/input-validity task, one required Turtle `while` task; explanation gate | 10 retrieval/addendum + 25 model/trace + 40 core lab (incl Turtle) + 15 exit = 90 |
| 28 Mar | 5.4 nested | Recap `end`, two-loop trace including variable inner count; print/grid and actual nested Turtle, own-word correctness. Recover 5.2 step practice if needed. | 10 retrieval + 25 teaching + 45 core lab + 10 exit = 90 |
| 4 Apr | 6.1 | String type, empty, indexing, `len`, bounds/negative positions; independent index vs value. Use earlier input/arithmetic skill as quick retrieval. | 10 + 25 + 45 + 10 = 90 |
| 11 Apr | 6.2 | `+`, `*`, `in`, character loop; introduce simple named methods `upper`, `lower`, `count`, **`isnumeric`** while fresh, defer remaining method coverage to 2 May. Recover string-counter task. | 10 retrieval + 25 operators + 15 early methods + 30 integrated core + 10 exit = 90 |
| 2 May | 6.3+6.4 | All slicing bounds/step/reversal; remaining named methods `find`, `startswith`, `endswith`, `isalpha`, `replace`; practice all named methods by 2 May and mandatory `turtle.write`. Don't try two original 90-min lesson plans. | 5 retrieval + 30 slicing + 20 methods + 30 integrated tasks incl write + 5 exit = 90 |
| 9 May | 7.3 | Random selection/validation, simple simulation, count/sum, pattern identification including min/max; make L4 random Turtle walk required. | 10 mixed patterns + 25 random + 40 core simulation/drawing + 15 independent check = 90 |
| 16 May | 8.1+8.3 | No-parameter recap with actual drawing (use L5 or 8.2 mini-task), named arguments/parameters with examples, at least one one- and two-parameter write. Preserve approved return-lite at bounded depth or move it to additional practice. | 15 no-parameter/Turtle + 30 parameter model/trace + 35 core practice + 10 exit = 90 |
| 23 May | 8.4 | Local/global distinction, input vs parameter, read vs modify; use required parameter+global Turtle L5 to consolidate all Ch.8 outcomes. | 10 retrieval + 25 scope/global + 40 core lab + 15 independent check = 90 |
| 30 May | 9.1+9.2 | Event/listener/response, callback vs call, Turtle character click; register/run; object-style exercise if missed earlier. | 10 retrieval + 20 model + 45 one working click program + 15 check = 90 |
| 6 Jun | 9.3+9.4 | Screen click and keyboard as two distinct skills, `listen`, screen coordinates. Increment same project, require simple independent handlers for both. Demonstrate timer preview if time permits; not assessment yet. | 10 retrieval + 25 screen + 25 keyboard + 25 combined practical + 5 exit = 90 |
| 13 Jun | 9.5 (+ essential 9.6 integration if needed) | Timer/animation, delay, callback registration, guarded state and one small integrated click+key+timer game. Finish all nine chapters and brief whole-year retrieval. Avoid five large game assignments. | 10 retrieval + 25 timer model + 35 core timer and game increment + 20 independent check/review = 90 |
| 20 Jun | 9.6 | If separate exam slot is arranged: integrative checkpoint, whole-year revision/recovery, individual explanation and modification. If approved test now: whole-year test in this slot; move all mandatory 9.6 integrated work to 13 June. | 90 (but confirm actual teaching/test day) |

**Strong preference:** hold the cumulative assessment in a separately authorized school test period after all required materials are taught (and early enough for grading), rather than relying on 20 June. If required by school to test earlier than 13 June, this table cannot be accepted as-is. Move event teaching earlier using an extra period or teacher-approved replan; do not assess students on a timer lesson they have not received. A June 13/20 test option is conditional on actual school operations and report deadlines. If no separate time exists, acknowledge reduced depth or arrange additional supervised practice—not removal of required annual content. One common game-project thread can recover some time across 9.1–9.6, but the capstone is only complete once all required separate handlers and timer behavior have been independently practiced.

The year-end test should be announced early, not merely discussed shortly before the date. Include homework access alternatives and protect classroom independent writing: optional at-home work cannot be the sole opportunity for an official objective.

## 6. Whole-year assessment blueprint — different from MAFMAR scope

The teacher has made the critical requirement explicit: **all nine chapters are in scope**. This means the published scope, review pack, question bank and delivered test should collectively sample the whole syllabus. It does not mean each of 49 objectives needs its own separate question on a single 90-minute paper; that would be unmanageable. For practical environment setup, some criteria can use an authenticated in-class performance checklist while a short written question tests concepts. A cumulative paper plus small practical portion is my preferred design (subject to school format). Confirm whether the exam is written, computer-based or mixed; we should not pretend a paper Turtle/GUI trace demonstrates the same construction skills as a running interactive program.

### 6.1 Illustrative 100-point weighting, to approve before authors build the exam

These weights are my **proposal**, not an official Ministry marking specification. Official chapter hours inform the balance, but overlapping constructs are naturally assessed together. Count any item's marks only once; a cross-chapter solution can provide coverage evidence for several objectives without double-counting its marks.

| Chapter | Proposed points | Evidence / item family |
|---|---:|---|
| 1 Introduction and conventions | 5 | short complete sequence and documented function call; practical IDE/save evidence if format permits |
| 2 Turtle basics | 10 | position/heading/pen trace and tiny actual drawing or code completion |
| 3 Variables, input and arithmetic | 8 | independent input/conversion/calculate/output, division/remainder and one appropriate math item |
| 4 Conditions | 10 | construct condition/Boolean table, `and/or/not`, boundary and `elif`/nesting |
| 5 Loops | 14 | choose `for`/`while`, trace finite/nested loops, write a terminating while and/or a nested program; explain termination and correctness |
| 6 Strings | 14 | index/len, concatenation/repetition/membership, slice start-stop-step, named method selection/use (`isnumeric` and others); incorporate `write` if combined with Turtle |
| 7 Algorithms | 12 | select counter/accumulator/min/max, write one genuine algorithm, random range reasoning/use |
| 8 Functions | 13 | write and call parameterized non-returning function, trace local/global and actual Turtle building block; approved return-lite assessed only if explicitly in teacher's annual scope |
| 9 Events | 14 | distinguish character vs screen handlers, callback name/signature/keyboard listen, timer animation; build or complete a short interactive program |
| **Total** | **100** | Whole syllabus, not March focus |

Within the available exam duration, prioritize genuine program construction and explain/trace/debug as complementary evidence, not a mostly multiple-choice assessment. I would aim for at least roughly 35–45% of the score on independently written or completed substantive code rather than all short outputs, but the time and school format must dictate final weighting. A final lab/game may complement the cumulative test but cannot replace it: e.g. the game demonstrates global, functions, callbacks, conditionals and timer, but it does not automatically require slicing, `math`, integer division, `while` termination, nested-loop reasoning or max/min. Build these into separate questions or integrated prompts.

### 6.2 Full-year question-bank architecture

Create an annual matrix with objective IDs from §3 and the additional concept rows; for each, add two appropriately distinct bank items (trace/explain and write/apply as applicable), sample solutions and rubric, boundary cases, taught-date, grade and test-question ID. For example:

- **Core foundations:** given a general shopping/measurement problem, select input types, write calculations including appropriate division/remainder or math library use, and print a friendly result. Not simply the same ticket task as the pre-March test.
- **Boolean:** `and`, `or`, `not`, truth table both directions and conditional boundaries; construct an actual condition based on words/table.
- **Loops:** when to choose `for` vs `while`, trace nested loops with constant and dependent inner bounds, zero-iteration case, update that reaches termination. Write a genuinely terminating loop with variable stopping condition.
- **Strings:** distinguish index/value, `len` and empty string; concatenate, repeat and membership; select and apply slicing/methods to text (randomize context without introducing regex or collections). Include exact `isnumeric()` in a real task. Provide a string-method reference only if the teacher chooses to allow it; using a method correctly is more important than memorizing all spellings.
- **Patterns:** identify without being told "counter" or "accumulator," use first-data initialization for extrema, verify ties/negative values, random endpoints and possible outcomes. Real Turtle+algorithm example if appropriate.
- **Functions:** create, define and invoke non-returning functions with/without parameters, explain argument order, scope and `global`, demonstrate a graphic helper; include return-lite only according to clarified teacher policy.
- **Events:** identify which event registration is needed in different scenarios; trace state over successive clicks/keys; distinguish proper callback registration from immediate call; implement timer step/termination and explain event response order. Use given starting state or actual practical environment, not undefined APIs or complex project scaffolding.
- **Integrated examples:** draw/write text using Turtle after string manipulation; register a click handler with `x, y` and a keyboard handler with no mouse coordinates; update state using a counter and known helper. Assess each named construct intentionally rather than magically assuming a game "covers everything."

Candidate duration: 60–90 minutes written/practical depending on actual task count and school slot, not a teacher-approved duration. If practical work is required but classroom hardware access is uneven, design a fair written paper plus individually verified practical checkpoint under uniform conditions. Pilot with novice timing and realistic Hebrew code reading. No final-test question should introduce an unlearned API, assumed list type, dictionary, OOP construction other than approved Turtle bridge, exception handling, recursion depth or advanced return mechanics. These are outside the official stated objectives (unless a teacher explicitly approves extension), and are not a substitute for required annual topics.

### 6.3 Revision throughout the post-exam months

Do not treat the March exam as the last practice of early topics. Reserve 5–10 minutes of spaced retrieval in each standalone or merged lesson, replacing duplicate warm-ups rather than adding class time. Cycle (1) arithmetic/variables/math; (2) conditions/truth tables; (3) Turtle coordinates/pen/graphics; (4) loops/pattern choice; then (5) strings, (6) scope/parameters, (7) event handlers and timer. Track both grades. Add a short cumulative mixed practice task every 2–3 weeks. The existing labs provide a useful question bank; use a new problem in the final assessment, not an exact repeated class prompt.

## 7. Author verification and acceptance protocol

I recommend writing this audit into an annual coverage register rather than relying on `course-map.md`'s "built"/"remaining 0" indicator. Suggested columns per row:

```
Official objective ID | official PDF page | March test? | annual test? |
repo deck + slide | lab/homework + question | actual planned date |
G7 delivered / independently correct | G8 delivered / independently correct |
annual test or practical evidence ID | unresolved issue | owner | status
```

The annual test flag should be true for all official content (with procedural objectives allowed a complementary practical check), and separately mark broader teacher-approved additions. The March field is solely for the national exam. Update the official traceability file and `course-map.md` to have distinct statuses: **material exists → reviewed technically/visually → scheduled → delivered by grade → practiced independently → annual assessment evidence**. "Core" must not mean merely "March focus"; rename e.g. `MAFMAR-core` vs `annual-core` vs `extension`. Any official annual objective labeled optional solely due to focus is a release blocker.

Author verification loop (use this workflow for Claude or another author):

1. Read the full PDF section, including overview topic, performance objectives, teaching guidance, assessment guidance and hour table. Match each objective to specific slide, task and answer/rubric. Preserve teacher-approved sequencing, teaching methods and deviations unless the change is explicitly proposed for approval.
2. For each non-C row and supplemental G1–G10, implement a coherent correction in deck, teacher notes, lab/HW and key as needed. If an older brief already contains the exercise, reuse/promote it instead of needlessly rebuilding. Retain all named annual constructs.
3. Fit the correction into the actual dated meeting minutes for G7 and G8; mark essential and optional tasks clearly. If not feasible, stop and escalate the time conflict. Do not write 90 + 90 inside one 90-minute slot, mark all annual topics covered simply because their assets exist, or remove required topics as "not in focus."
4. Verify runnability, exact output and edge cases. For annual Turtle/events, run the actual GUI and test handler signatures, screen vs object click, keyboard focus, pen state, timer boundary/order, fast start/stop and clean exit. For `math`, use meaningful input values; for methods, use correct official names and edge cases. Keep known Python code LTR inside Hebrew RTL page layout. Review actual exported Hebrew DOCX/HTML on school screen and in print, including question ordering, punctuation and answer spaces.
5. Verify the whole-year assessment blueprint explicitly covers Chapters 1–9 with no annual gap hidden by a March exclusion. Each tested topic must have been taught to both grades before the assessment; if format/time forces a compromise, state it to the teacher and record authorized alternative evidence rather than silently omitting content.
6. Record a concise REPORT+CHANGES entry and a dated revision with exact paths and test evidence. Update `course-map.md`, `class-progress.md`, `CONTENTS.md`, all affected keys and the post-March plan, leaving prior historical delivered-version notes/history intact. Verify exports in the target Downloads folders. Do not mark not-yet-reviewed future lesson packages as teacher-approved merely because they are built.

**Release criteria:** annual objective matrix has no unresolved G/P rows unless teacher has explicitly authorized a dated remedy before assessment; official concepts taught/practiced including Turtle integrations; both grades verified independently; exam date and blueprint approved; materials and rubrics validated.

## 8. Decisions I need the teacher to confirm

1. **Final-exam date, duration and format:** when is the cumulative test, when are grades due, and is a dedicated test slot outside Sundays available? June 20 may not be usable, and the current plan has no spare session. March focus does not answer this operational question.
2. **Scope extensions:** confirm `not`/`elif`/`+=` as already approved Classroom content; should return-lite also be *scored* in the year-end test, or taught but only lightly reviewed? My proposed core respects the PDF's explicitly non-returning functions requirement. The discrepancy in new 8.3 practical return exercises needs one policy.
3. **Actual evidence:** verify both classes completed truth-table reverse construction, 2.4 coordinates/object-style bridge, and original 3.1 variable-driven Turtle square. If not, make them required micro-recovery tasks. Don't infer these from repository "built" or "done" flags.
4. **G1–G10 plan:** approve the small mandatory additions/substitutions (especially `math`, `isnumeric`, Turtle write, while/nested drawings, and annual timer practice). Where current timings cannot accommodate a core topic, approve additional teaching or a different sequence—not omission.

## 9. Final recommendation

The existing annual organization is fundamentally sound and the new post-March content is substantial. The course **should not be restarted, and no entire unit needs to be rebuilt**. The outstanding changes are targeted: a handful of official constructs need explicit in-class teaching and assessment; some Turtle/algorithm transfer tasks must be promoted from optional; the 8.2/early-unit delivery gaps need a real landing point; and the cumulative exam needs its own planned time and specification. Both the national-exam track and entire-year track should now be maintained explicitly.

**Neither "not in the focus" nor "there is an HTML deck" is evidence that a required annual objective may be omitted.** Use the 49-objective matrix and supplemental checklist to close every gap before the year-end test.

---

### Evidence trail

- Primary annual curriculum `docs/ministry-source/python-a.pdf`, pp.3–5 overview, Ch.1 p.6; Ch.2 p.7; Ch.3 p.8; Ch.4 p.10; Ch.5 pp.11–12; Ch.6 pp.13–14; Ch.7 p.15; Ch.8 p.17; Ch.9 pp.18–19. `docs/ministry-source/focus-python-a-tashpaz-he.pdf` is used only to classify March focus.
- Current GitHub revision above; changes since preceding audit `aff12fc889d5cc36df8f08125a9de0cae935ed2f` (post-exam materials), `51122ab60e17f51ba070354f9b5d48cc5bc63aed` (P0 fixes), and `85cfacac3a52a983df0393baa20495c5cec57514` (review record). `course-map.md`, `class-progress.md`, `CONTENTS.md`, `docs/ministry-program/{README,traceability,audit-summary}.md`; exact lesson references in matrix and corrective register. The cited sources are the repo's copies of official and ministry-alignment materials; no other unverified external syllabus version was substituted.
- Lesson D, L, H, N refer to `units/<unit>/lessons/Lxx-<slug>/slides-draft-he.html`, `units/<unit>/assessment/Lxx-<slug>-lab-he.docx`, `...-homework-he.docx` and `units/<unit>/teacher/Lxx-<slug>-notes.md`, respectively; solution keys are under that teacher folder. Older briefs and reference `.py` are not mistaken for delivered student practice. All reported statuses describe material availability and the documented schedule, not observed learning outcomes; the latest local export and rendered Hebrew layout have not been independently checked.
