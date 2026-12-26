# Board answers · 4.3 if/if-else (teacher-only, do not distribute)

Reveal content for `lessons/L03-if-else.html` when opened as the in-class projector board (keypress/click to reveal). **Never copy this file into `lessons/` or `assessment/`.**

Headings below must match `lessons/L03-if-else.md`'s own `## ` headings exactly (the build script keys reveals off that exact text); everything here is sourced from the already-approved [`L03-if-else-notes.md`](L03-if-else-notes.md) and the lab key, nothing invented.

**Correction (2026-12-26):** the teacher flagged that the lesson page asked students to wrap each task in a `def`-named function, even though students have not reliably retained `def`/function syntax since its brief intro in 1.1 — this overrides that part of the originally-approved plan. Every task below is now plain top-level code (`input()`/`if`/`else`, no `def`); function practice returns when Unit 8 covers it properly. The reference sheet ("דף עזר") also moved from the lesson's opening to just before the exit ticket — it's review/cheat-sheet material, more useful before a test than as the first thing shown during first-exposure teaching.

**Correction 2 (2026-12-26, same day):** the class will not be in the computer lab tomorrow. Every task on the lesson page was reworded from "write code that..." to "predict what this program will print for test values ..." — the teacher demonstrates by running the code on their own machine (projected), students predict first and write answers in their notebook, then the teacher runs it and the class checks. The code blocks below are unchanged (they were already the hidden reveal answer, now doing double duty as what the teacher actually projects/types); only the lesson page's *visible* task wording changed, not this file's content.

## חזרה: השוואות וקשרים לוגיים (4.1–4.2)

| `age` | 11 | 12 | 18 | 19 |
|---|---|---|---|---|
| `is_teen` | `False` | `True` | `True` | `False` |

הגבולות (12 ו-18) נכללים בגלל `>=`/`<=`.

## 1. חימום: טבלת מעקב

| `amount` | `amount >= 50` | הפלט |
|---|---|---|
| 49 | `False` | `Delivery fee`, `Order saved` |
| 50 | `True` | `Free delivery`, `Order saved` |
| 80 | `True` | `Free delivery`, `Order saved` |

50 נכלל כי התנאי הוא `>=`.

## 2. משימה 1: עובר או לא

```python
score = int(input("Score: "))
if score >= 60:
    print("Passed")
else:
    print("Try again")
```

בדיקת גבול: 59 → `Try again`, 60 → `Passed`, 61 → `Passed`.

## 3. משימה 2: מצאו את הבאגים

הודעות השגיאה מופיעות בדיוק בסדר הזה — מתקנים אחת בכל הרצה:

1. `if score = 100` ← `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` → תיקון ל-`==`
2. `if score == 100` (בלי `:`) ← `SyntaxError: expected ':'` → מוסיפים `:`
3. `print("Perfect")` לא מוזח ← `IndentationError: expected an indented block after 'if' statement on line 3` → מזיחים
4. `print("Not perfect")` לא מוזח ← `IndentationError: expected an indented block after 'else' statement on line 5` → מזיחים

```python
score = int(input("Score: "))
if score == 100:
    print("Perfect")
else:
    print("Not perfect")
```

## 4. משימה 3: מסננת קלט

```python
battery = int(input("Battery: "))
if battery >= 0 and battery <= 100:
    print("Valid battery")
else:
    print("Invalid battery")
```

בדיקות: ‑5 → `Invalid battery`, 0 → `Valid battery`, 57 → `Valid battery`, 100 → `Valid battery`, 101 → `Invalid battery`.

## 5. משימה 4: הגדול משניים

```python
first = int(input("First: "))
second = int(input("Second: "))
if first >= second:
    print("Largest:", first)
else:
    print("Largest:", second)
```

בדיקות: (3, 8) → `Largest: 8`, (9, 2) → `Largest: 9`, (5, 5) → `Largest: 5`. כששניהם שווים, התנאי `>=` עדיין נכון, אז מודפס הערך (הזהה) של שניהם — זה לא משנה הלכה למעשה איזה משתנה "ניצח".

## 6. משימה 5 (אתגר): ספרות

```python
number = int(input("Two-digit number: "))
tens = number // 10
ones = number % 10
if number % 2 == 0:
    print("Sum:", tens + ones)
else:
    print("Product:", tens * ones)
```

בדיקות: 24 → `Sum: 6`, 35 → `Product: 15`, 10 → `Sum: 1`, 99 → `Product: 81`.

## בדיקת יציאה: כתבו במחברת

1. מתי גוף ה-`if` רץ? — כשהתנאי `True`.
2. מה מסמנת ההזחה? — אילו שורות שייכות לגוף ה-`if`/ה-`else`.
3. כמה מסלולים של `if/else` רצים בהרצה אחת? — בדיוק אחד.
