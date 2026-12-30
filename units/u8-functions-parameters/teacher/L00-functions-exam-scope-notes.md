# Addendum — Unit 8 functions pulled forward for the exam (P9, Sun 14 Feb 2027)

## Grade 7 / Python A · exam-first re-plan, 2026-12-30
### Topic: Functions without Parameters — Define, Call, Naming and Documentation

**Why this file exists:** the 15 Mar exam covers writing and calling a function, but the official Unit 8 (8.1–8.4) is scheduled for **after** the exam in the exam-first order. This is a standalone, exam-scope-only subset built for P9 — **not** a trim of 8.1 or 8.2, and it changes neither of those files. 8.1/8.2 stay intact for their real post-exam meetings, where this material will mostly be review. Tracked as plan ID P9 in `course-map.md` and `class-progress.md`, not as a numbered Unit 8 meeting — it has no row in `course-map.md`'s "Meeting log" and (per this file's "Addendum" status) is not counted as a separate meeting by `tools/check-repo.py`, so it needs no slide PDF.

**Scope, deliberately narrow:** define (`def`), call, call order vs. definition order, function naming (a verb describing what it does), one-line documentation (a comment above each function). **Explicitly excluded:** parameters, return values, Turtle (all deferred — see `course-map.md`'s coverage-gap table). This mirrors 8.1's structure/call content and 8.2's "functions without parameters + main()" pattern, both with Turtle removed and a documentation/naming section added.

**Status:** New for the 2026-12-30 re-plan — not yet taught, not yet reviewed by the teacher.
**Duration:** 90 minutes, shared with **Q3 quiz** (Unit 7, 15 min) — see the retimed schedule below.
**Structure:** Lab + Lab (25 min guided practice, then 50 min lab, then 15 min quiz)
**Minutes (theory / practice):** 0 / 75 (+ 15 min Q3 quiz)
**Current tool:** Thonny
**Tool-dependence rule:** Keep lesson content IDE-neutral. Any tool-specific instruction must be isolated and labeled **Tool Note – Thonny**.

---

## 1. Position in the exam-first calendar

| Meeting | Focus |
|---|---|
| P8 (7 Feb) | 7.2 accumulator, average, minimum and maximum |
| **P9 (this, 14 Feb)** | **functions: define, call, naming, documentation (no parameters, no return)** + Q3 quiz |
| P10 (21 Feb) | Mixed lab (all examined chapters) + T2 test |

This has no equivalent row in the official 31-meeting sequence: it previews part of 8.1 and 8.2, which are taught in full after the exam (see the Meeting log in `course-map.md`, rows "8.1" and "8.2").

---

## 2. Official Scope Used in This Meeting

From the Ministry program, Chapter 8 (python-a.pdf p.17):

| Official goal / concept | Covered here |
|---|---|
| Define a function (`def`) with no parameters | ✅ warm-up, Tasks 1–3 |
| Call a function, understand the call transfers control to the function body | ✅ warm-up, all tasks |
| Call order is set by the calls, not by the order of definitions | ✅ Task 2 (`main()`), exit check |
| Function naming and documentation | ✅ §2, all tasks |
| Concept: function (ministry: also "פעולה") | ✅ |

### Deliberate exclusions
No parameters, no return value (8.3), no Turtle (deferred — see `course-map.md`'s coverage-gap table), no `global`/scope (8.4). The no-functions-before-Unit-8 rule does not apply here by definition — the whole point of this meeting is to teach functions early, for the exam.

---

## 3. Lesson Goal

**A function gives a name to a piece of code: you write it once (define) and call it wherever you need it (call). A good name describes what it does; a short comment above it documents that.**

---

## 4. Core Mental Models

```python
def show_menu():          # 1. define: creates the function, doesn't run it yet
    print("1. Products")
    print("2. Cart")


show_menu()                # 2. call: runs the body now
```

- Definitions can appear in any order in the file; **execution order is set by the calls**.
- A function name should be a verb describing the action (`show_menu`, `draw_square`), not `f1` or `x`.
- One comment line above each function, saying what it does.

---

# 5. First 25 Minutes — Guided Practice

| Clock | Activity |
|---|---|
| 0–1 | Title: functions without parameters |
| 1–6 | **Warm-up:** `show_title()` called before it's defined — run it, read the `NameError`, fix the order |
| 6–7 | Answer: Python runs top to bottom; a function must be defined before it's called |
| 7–14 | Define/call/name/document (above), with the menu example |
| 14–18 | **Naming:** good vs. bad names (`show_menu` vs `f1`) — students rename three bad examples on the board |
| 18–22 | `main()` pattern: several small functions, one `main()` that calls them in order — why this helps (read top to bottom, test one function at a time) |
| 22–25 | Lab tasks |

### Minute plan (sums to 90, including the Q3 quiz)

| Block | Minutes | Running total |
|---|---:|---:|
| Title + warm-up + answer | 6 | 6 |
| Define/call/name/document | 7 | 13 |
| Naming exercise | 4 | 17 |
| `main()` pattern | 5 | 22 |
| Lab tasks | 3 | 25 |
| Task 1: `welcome()` | 10 | 35 |
| Task 2: menu + `main()` | 15 | 50 |
| Task 3: report card (naming + documentation graded) | 20 | 70 |
| Document and save | 5 | 75 |
| **Q3 quiz** (Unit 7, see `units/u7-algorithmic-problems/assessment/q3-quiz-he.html`) | 15 | 90 |

Guided practice 0–25 (25), lab 25–75 (50), quiz 75–90 (15).

---

# 6. Lab — 50 Minutes

Starter: reuses [`Functions_Starter.py`](../exercises/Functions_Starter.py) (same warm-up as 8.1). Reference: [`ExamScopeFunctions_Reference.py`](solutions/ExamScopeFunctions_Reference.py).

## 25–35 — Task 1: `welcome()`

One function, called three times: prints `Welcome` and `Let's code`. A comment above it.

## 35–50 — Task 2: menu and `main()`

`show_title()` prints `=== GAME ===`; `show_options()` prints the three menu lines; `main()` calls both, in order. Test: output must follow the call order in `main()`, not the definition order in the file.

## 50–70 — Task 3: report card

`show_header()` prints `=== Report Card ===`; `show_average()` reads 3 grades (one at a time) and prints their average; `main()` calls both. Test 80, 90, 70 → `Average: 80.0`. **Grade naming and documentation explicitly here**: this is the task where sloppy names (`f()`, `x()`) or a missing comment should be called out.

## 70–75 — Document and save

Save As `G7_U8_M0_Functions_<Name>.py`. Check every function has a one-line comment above it.

---

# 7. Misconception Risks

| Misconception | Correction |
|---|---|
| A function runs as soon as it's defined | It only runs when called |
| Definition order = execution order | Execution order follows the calls |
| Any name is fine (`f1`, `x`) | A name should be a verb describing the action |
| The comment is optional | It's graded here: one line above every function |
| `main()` is a Python keyword | It's just a name we chose — any name works |

---

# 8. Assessment Evidence (formative)

- Warm-up: explains the `NameError` and the fix
- Naming exercise: renames three bad examples
- Task 2: output follows call order, not definition order
- Task 3: every function named as a verb, documented with a one-line comment
- Q3 quiz (Unit 7 content, administered at the end of this meeting)
