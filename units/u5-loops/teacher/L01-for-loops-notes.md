# Unit 5.1 — Repetition and Loops

## Grade 7 / Python A · Lesson Strategy v1
### Topic: Why Loops — `for` and `range`, with `range`'s step folded in

> **Correction, 2026-12-30 (exam-first re-plan, then corrected again the same day):** this meeting is now Sun 10 Jan 2027 (plan ID P5, moved a week earlier from the originally re-planned 17 Jan once it turned out 27 Dec was not actually lost — 4.3 was taught then), and it is no longer 5.1 alone. 4.1/4.2 had already taken two meetings instead of one, leaving a 1-slot deficit against the Sundays left before 15 Mar (down from the 3-slot deficit first assumed). The deficit is still absorbed the same way: **5.2's range-with-a-step is folded into this meeting as a short extension** (§6a below) instead of getting its own 90-minute meeting, and the meeting closes with the **Q2 quiz** (Unit 4, 15 min) instead of a spoken exit check. 5.2's own full lesson page (`L02-range-with-step.md`) is **not used before the exam** — its Turtle tasks (polygon, spiral, star) and the Boom-7/sequences extras stay there, parked for whenever Unit 5 gets its remaining time post-exam (tracked in `course-map.md`'s coverage-gap table, same as 4.4's deferred Turtle task). Also: student-facing tasks below drop the function-wrapper wording ("כתבו פונקציה בשם X()"), per the Unit 4.3/4.4 precedent — functions aren't taught until Unit 8. The §6/§7 minute tables below are the **original** v1 plan (45 knowledge + 45 lab, no step extension, no quiz) and are superseded by the retimed table immediately after this note.
>
> **Retimed for P5 (90 min total):** 0–40 knowledge+guided (5.1 core, trimmed ~5 min by merging the loop-variable and running-total traces into one demo) · 40–46 lab warm-up (why only one number) · 46–53 Task 1 (six lines) · 53–62 Task 2 (sum to n, trimmed from 14 to 9 min) · 62–73 **range-with-a-step extension**, Turtle-free (step/negative-step table, one write task: countdown) · 73–75 document and save · 75–90 **Q2 quiz** (Unit 4, 15 min, replaces the spoken exit check). Task 3 (times table, was 74–82) drops from in-class — optional take-home only, same as it already was reduced to "optional."

**Status:** Approved by the teacher  
**Duration:** 90 minutes  
**Structure:** 45 min Knowledge + Guided Practice, then 45 min Lab  
**Minutes (theory / practice):** 45 / 45  
**Current tool:** Thonny  
**Source of inspiration:** the teacher's draft `unit5_meeting1_for_basics.pptx` (Hello ×5 warm-up, `range` boundary task, loop-variable trace, counter and running total, indentation bug kept; `+=` taught as recognition of `x = x + 1`, see section 5)  
**Tool-dependence rule:** Keep lesson content IDE-neutral. Any tool-specific instruction must be isolated and labeled **Tool Note – Thonny**.

---

## 1. Position in Unit 5

| Meeting | Focus | Theory / practice minutes |
|---|---|---|
| **5.1 (this)** | **why repeat → `for` + `range(n)` → loop variable → trace → running total → `range` with a step (short, from 5.2) → Q2 quiz** | 45 / 45 (+ step extension, not in the official split) |
| 5.2 (not met before the exam) | Turtle polygons/spirals/star, Boom-7, sequences — the rest of 5.2 beyond the step basics taught above | 0 / 90 |
| 5.3 | `while`: condition, update, endless loop, input until valid, sentinel, for vs while | 45 / 45 |
| 5.4 | loops inside loops, rolling execution, unit checkpoint | 0 / 90 |

---

## 2. Official Scope Used in This Meeting

From the Ministry program, Chapter 5 (python-a.pdf p.11–12):

| Official goal / concept | Covered here |
|---|---|
| 1. Identify problems that need repetition | ✅ warm-up (Hello ×5 → ×100) |
| 5. Write code with bounded repetition | ✅ Tasks 1–3 |
| Concepts: bounded repetition, range, loop variable | ✅ |
| Teaching: neutral pseudo-code "repeat n times" | ✅ slide 3 |
| Teaching: emphasize the loop variable, `for item in range(n)` | ✅ |
| Assessment: trace; count how many times a loop runs | ✅ predictions, trace tables |
| Exam notation: `+=` read as shorthand (ministry decks 12.1, 13.1, exam items) | ✅ recognition, 3 min theory + 2 min lab |

Official topics and minutes used: "why repetition" (45 theory) + 45 practice of "bounded and conditional repetition".

### Deliberate exclusions
`while` (5.3), nested loops (5.4), Turtle (exam-first order — the step extension below is plain print/countdown, no polygons). `+=` is **recognition only**: students read `total += number` as "the same as `total = total + number`"; the long form stays the main form and the one students write first (approved deviation, teacher ruling 2026-11-13; the ministry decks and exam items use `+=`). From 5.1 on, `+=` may appear in Units 5–9.

---

## 3. Lesson Goal

**Describe the action once, and say how many times to repeat it.**

---

## 4. Student-Facing Objectives

1. Recognize repetition in a task and write "repeat n times" as pseudo-code.
2. Write `for i in range(n):` with a colon and an indented body.
3. Predict the values of `range(n)` and `range(start, stop)` — stop is not included.
4. Use the loop variable inside the body.
5. Trace a loop in a table, one row per round.
6. Keep a running total: start before the loop, update inside it.
7. Read `total += number` as `total = total + number` (recognition only).

---

## 5. Core Mental Models

- **The body repeats, the rest runs once.** Indented lines are inside the loop.
- **`range(5)` = 0, 1, 2, 3, 4** — five values, starting at 0, stopping before 5.
- **`range(1, 6)` = 1 … 5** — to include 5, stop at 6.
- **Running total:** `total = 0` before the loop; `total = total + number` inside it; print the final total after it.
- **`+=` is a shorthand:** `total += number` means exactly `total = total + number`. Same for `-=`. Long form first; the short form is for reading code you meet in exam items.
- **Terminology bridge:** the ministry says **פעולה** for what we call a function (`def`); say both words when giving the tasks ("כתבו פונקציה — בשפת משרד החינוך: פעולה"). The loop variable also appears as "משתנה הלולאה".
- **Loop variable name:** any name — `i`, `number`, `item` (exam items write `for item in range(...)`).

---

# 6. First 45 Minutes — Knowledge + Guided Practice

| Clock | Activity |
|---|---|
| 0–1 | Title: why loops — `for` and `range` |
| 1–6 | **Warm-up:** print `Hello` five times — two ways. Which is easier to change to 100? |
| 6–10 | Answer: five `print` lines vs `for i in range(5): print("Hello")`. Pseudo-code: "חזור 5 פעמים: הדפס Hello" |
| 10–15 | Structure: `for i in range(4): print("Round", i)` then `print("Finished")` → `Round 0` … `Round 3`, `Finished` |
| 15–18 | **Predict:** `for i in range(3): print(i)` then `print("Go")` |
| 18–21 | Answer: `0 1 2 Go`; `range(5)` stops before 5 |
| 21–25 | **Students:** change `range(5)` so it prints 1 to 5 |
| 25–27 | Answer: `range(1, 6)` |
| 27–33 | Loop variable: `square = number * number` for `range(4)` → 0 0 · 1 1 · 2 4 · 3 9, with a trace table. Say once: the name is free — `for item in range(4)` works the same |
| 33–38 | **Students trace** a running total: `total = 0`, `for number in range(1, 5): total = total + number`. Trace table with a variable column and a cumulative output column (ministry deck 12.1 layout) |
| 38–40 | Answer: total 1, 3, 6, 10; `Final total: 10` |
| 40–43 | **`+=` as recognition:** put `total = total + number` next to `total += number`; trace both on the board — same result. `-=` works the same way. "The long form is still how we write it; you will see the short form in exam items" |
| 43–45 | Lab missions |

---

# 7. Lab and Step Extension (retimed for P5, 40–90)

Starter: [`Loops_Starter.py`](../exercises/Loops_Starter.py). Reference: [`Loops_Reference.py`](solutions/Loops_Reference.py). Student-facing wording below says "כתבו קוד ש..." not "כתבו פונקציה בשם X()" (functions aren't taught until Unit 8) — the reference solution keeps one function per task for the teacher's own use.

## 40–46 — Warm-up: why only one number?

```python
# Warm-up: why does this print only one number?
for i in range(4):
    value = i * 2
print(value)
```

Predict, then run → `6`. The `print` is outside the loop, so it runs once, after the last round. Fix: write it again with `print` indented into the loop → `0 2 4 6`. (Framed as "write it yourself", not "find the bug in given code" — the no-debug-task rule applies to lesson tasks too, not just labs.)

## 46–53 — Task 1: six lines

Print `Python is fun` six times with the round number from 1: `1 Python is fun` … `6 Python is fun` (`print(i + 1, "Python is fun")`).

## 53–62 — Task 2: sum to n

Read `n`; add 1 + 2 + … + n, printing `number = … total = …` each round and `Final total: …` at the end. Tests: 5 → 15, 10 → 55. Last 1–2 minutes: rewrite the total line as `total += number` and check that the output does not change (`sum_to_n_short()` in the reference). (Trimmed from 14 to 9 min to make room for the step extension and the quiz.)

## 62–73 — Step extension (from 5.2, Turtle-free)

New content, not a repeat of the knowledge block. Show the table:

| Range | Values |
|---|---|
| `range(1, 10, 3)` | 1, 4, 7 |
| `range(5, 0, -1)` | 5, 4, 3, 2, 1 |

Say once: a negative step counts down; `stop` is still never included. Task (write, not given-code-to-fix): read `n`, count down from `n` to 1, then print `Launch!`. Test with 5 and 1. (The polygon/spiral/star Turtle tasks, the Boom-7 challenge and the `sequences()` task from 5.2's own full lesson page are **not** taught here — parked for post-exam, see the correction note at the top of this file.)

## 73–75 — Document and save

Save As `G7_U5_M1_Loops_<Name>.py`.

## 75–90 — Q2 quiz (Unit 4, 15 min)

Replaces the spoken exit check. Student file: [`../../u4-conditional-execution/assessment/q2-quiz-he.html`](../../u4-conditional-execution/assessment/q2-quiz-he.html); key: [`../../u4-conditional-execution/teacher/q2-quiz-key-he.md`](../../u4-conditional-execution/teacher/q2-quiz-key-he.md). Covers 4.1–4.4 (comparisons, `and`/`or`/`not`, `if`/`else`, compound/rolling conditions) — nothing from today's loop content, since it closes out Unit 4.

**Take-home (0 class minutes):** Task 3 (times table, challenge — same content as the v1 plan's in-class optional task, now homework-only) plus the parked 5.2 extras above.

---

# 8. Misconception Risks

| Misconception | Correction |
|---|---|
| `range(5)` includes 5 | Stops before 5: 0–4 |
| `range(5)` starts at 1 | Starts at 0 |
| `total = 0` inside the loop | It resets every round — set it before |
| An unindented line repeats | Only the indented body repeats |
| The loop variable must be `i` | Any name: `number`, `side`, `row` |
| A negative step counts up, or `range(5, 0, -1)` includes 0 | Negative step counts down; `stop` (0 here) is still never included |

---

# 9. Assessment Evidence (formative + Q2)

- Predictions (warm-up, `range` values, running-total trace)
- Warm-up bug explained and fixed
- `sum_to_n()` tested with 5 and 10; the `+=` form gives the same output
- Countdown task tested with 5 and 1
- **Q2 quiz** (Unit 4, summative) closes the meeting — see §7
