# P10 — Mixed Review Lab (30 min) + T2 Test (60 min)

## Grade 7 / Python A · 21 Feb 2027, plan ID P10

**Status:** New for the 2026-12-30 re-plan — not yet taught, not yet reviewed by the teacher.
**Duration:** 90 minutes total — 30 min ungraded review lab (this file), then 60 min **T2 test** ([`t2-test-key-he.md`](t2-test-key-he.md))
**Current tool:** Thonny

Only 30 minutes for review this time (T2 itself takes 60, not 45 like T1). Units 3–5 were already reviewed in P6's mixed lab and tested in T1 (16 Jan–24 Jan); they are **not** repeated here. This lab focuses the limited time on the two topics tested for the first time on T2: Unit 7 (counter/accumulator/min-max) and the P9 functions addendum — both taught only in the last two meetings. Every task here is **reused from already-taught, already-approved material**, not invented new.

## 0–2 — Framing

Tell students: today is review for T2 (60 min, all examined chapters, right after this lab). This lab focuses on the two newest topics — Unit 7 and functions — since Units 3–5 were already covered before T1.

## 2–17 — Station 1: Unit 7 (counter, accumulator, minimum/maximum)

Source: [`u7-algorithmic-problems/teacher/solutions/Counters_Reference.py`](../../u7-algorithmic-problems/teacher/solutions/Counters_Reference.py) and [`Accumulators_Reference.py`](../../u7-algorithmic-problems/teacher/solutions/Accumulators_Reference.py).

1. Write the pass-count code (count grades of 55 and up out of 6) and test with 70, 45, 90, 55, 30, 85 → `4`.
2. Write the survey code (`y`/`n`/invalid, three counters) and test with `y y n x n y Y n`.
3. Write the donations code (filter out non-positive, `for`-based) and test with 50, 20, 100, 0, -5 → 3 donors, total 170.
4. Write the min/max code (6 grades) and test with 70, 45, 90, 60, 30, 85 → 30, 90.

## 17–30 — Station 2: Functions without parameters (P9 addendum)

Source: [`u8-functions-parameters/teacher/solutions/ExamScopeFunctions_Reference.py`](../../u8-functions-parameters/teacher/solutions/ExamScopeFunctions_Reference.py).

1. Write `welcome()` (prints two lines) and call it three times.
2. Write `show_title()` and `show_options()`, and a `main()` that calls both in order. Test that the output follows the call order, not the definition order (define `show_options()` first in the file, call `show_title()` first in `main()`, and confirm the output still starts with the title).
3. Write `show_header()` and `show_average()` (reads 3 grades, prints their average), with a `main()` that calls both. Test with 80, 90, 70 → `Average: 80.0`.

## 30–90 — T2 test

Collect devices/close files, distribute [`../assessment/t2-test-he.html`](../assessment/t2-test-he.html) (printed). 60 minutes, no computer. Key and scoring profile: [`t2-test-key-he.md`](t2-test-key-he.md).

## If time is short

Station 1's survey task (item 2) is the safest to drop — the pass-count and min/max tasks cover the same counter/accumulator/extremes ideas more directly. Do not drop Station 2 — functions were taught only one meeting ago (P9) and are examined for the first time on T2.
