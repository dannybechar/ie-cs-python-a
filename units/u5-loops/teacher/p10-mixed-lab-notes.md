# P10 — Mixed Review Lab (30 min) + T2 Test (60 min)

## Grade 7 / Python A · 21 Feb 2027, plan ID P10

**Status:** New for the 2026-12-30 re-plan — not yet taught, not yet reviewed by the teacher.
**Duration:** 90 minutes total — 30 min ungraded review lab (this file), then 60 min **T2 test** ([`t2-test-key-he.md`](t2-test-key-he.md))
**Current tool:** Thonny

Only 30 minutes for review this time (T2 itself takes 60, not 45 like T1). Units 3–5 were already reviewed in P6's mixed lab and tested in T1 (16 Jan–24 Jan); they are **not** repeated here. Every task here is **reused from already-taught, already-approved material**, not invented new.

**Correction, 30 Dec 2026 (later the same day):** the teacher has confirmed Turtle combined with conditions/loops/algorithms **is** on the mafmar exam after all, even though it is deliberately not taught in any lesson before the exam (see `course-map.md`'s coverage-gap table). This lab now has **three** 10-minute stations instead of two 13–15 minute ones, adding Turtle-combined practice as Station 3 — the only place before the exam where students actually write and run this combination. Stations 1–2 are trimmed accordingly, not dropped.

## 0–2 — Framing

Tell students: today is review for T2 (60 min, all examined chapters, right after this lab). Three quick stations: Unit 7, functions, and Turtle combined with what you already know.

## 2–12 — Station 1: Unit 7 (counter, accumulator, minimum/maximum)

Source: [`u7-algorithmic-problems/teacher/solutions/Counters_Reference.py`](../../u7-algorithmic-problems/teacher/solutions/Counters_Reference.py) and [`Accumulators_Reference.py`](../../u7-algorithmic-problems/teacher/solutions/Accumulators_Reference.py).

1. Write the pass-count code (count grades of 55 and up out of 6) and test with 70, 45, 90, 55, 30, 85 → `4`.
2. Write the min/max code (6 grades) and test with 70, 45, 90, 60, 30, 85 → 30, 90.
3. If time remains: the donations code (filter out non-positive, `for`-based), test with 50, 20, 100, 0, -5 → 3 donors, total 170.

## 12–22 — Station 2: Functions without parameters (P9 addendum)

Source: [`u8-functions-parameters/teacher/solutions/ExamScopeFunctions_Reference.py`](../../u8-functions-parameters/teacher/solutions/ExamScopeFunctions_Reference.py).

1. Write `show_title()` and `show_options()`, and a `main()` that calls both in order. Test that the output follows the call order, not the definition order.
2. Write `show_header()` and `show_average()` (reads 3 grades, prints their average), with a `main()` that calls both. Test with 80, 90, 70 → `Average: 80.0`.

## 22–32 — Station 3: Turtle combined (new, 2026-12-30 correction)

<div dir="rtl">

כל התלמידים כבר יודעים את פקודות ה-Turtle הבסיסיות מיחידה 2 (`forward`, `right`, `left`, `penup`, `pendown`). התחנה הזאת היא התרגול הראשון של Turtle **יחד עם** תנאים, לולאות ופונקציות — שילוב שלא נלמד באף שיעור לפני הבחינה, אבל כן עשוי להיבחן.

</div>

Source: [`u4-conditional-execution/exercises/Shapes_Starter.py`](../../u4-conditional-execution/exercises/Shapes_Starter.py) / [`Shapes_Reference.py`](../../u4-conditional-execution/teacher/solutions/Shapes_Reference.py) (Turtle + condition — this is 4.4's own original pre-deferral task, unused until now); [`u5-loops/lessons/L02-range-with-step.md`](../lessons/L02-range-with-step.md) §4–5 (Turtle + loop: `polygon()`, `spiral()`).

1. Write the shape-by-choice code: read `shape` and `size`; if `size` is 20–200, draw a blue square for `"square"`, a green triangle for `"triangle"`, else print `Unknown shape`; outside 20–200 print `Invalid size`. Test with square/150, triangle/100, hexagon/100 (→ `Unknown shape`), square/10 (→ `Invalid size`).
2. If time remains: write `polygon()` (a function that reads the number of sides and draws a regular polygon, side 80, turning `360 / sides`) and test with 3, 4, 6.

## 32–90 — T2 test

Collect devices/close files, distribute [`../assessment/t2-test-he.html`](../assessment/t2-test-he.html) (printed). 60 minutes, no computer. Key and scoring profile: [`t2-test-key-he.md`](t2-test-key-he.md).

## If time is short

Station 1's item 3 (donations) and Station 3's item 2 (`polygon()`) are the first to drop — both are marked "if time remains." Do not drop Station 2 or Station 3's item 1 — functions are examined for the first time on T2, and the Turtle+condition task is this course's only hands-on practice of a combination that may appear on the real exam.
