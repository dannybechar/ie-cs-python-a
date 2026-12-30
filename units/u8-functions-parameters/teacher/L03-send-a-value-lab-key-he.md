# מפתח למורה · מעבדה: יחידה 8.3 — שולחים ערך: פרמטרים וארגומנטים (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-send-a-value-lab-he.docx`](../assessment/L03-send-a-value-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L03-send-a-value-notes.md`](L03-send-a-value-notes.md)) ועל [`Parameters_Reference.py`](solutions/Parameters_Reference.py), בתרחישים שונים מהתרגילים שבדף השיעור עצמו (`pool`, `repeat_message`, `draw_square`, `absolute_value`, `sign_text`) — אותם מושגים, דוגמאות חדשות. כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** אין ארגומנטים כברירת מחדל ואין ארגומנטים לפי שם. `return` מלמדים כאן "קליל" (סטייה מאושרת D2): פונקציה שמחזירה ערך פשוט יחיד (מספר או מחרוזת), לשימוש ב-`print(...)` או באחסון במשתנה — לא החזרת כמה ערכים, לא `None`.

## 1 — ספירה לאחור · 15 נק׳

```python
def countdown(start):
    for number in range(start, 0, -1):
        print(number)


countdown(5)
```

ניקוד: 8 נק׳ על פונקציה עם פרמטר `start` ולולאה שסופרת לאחור (`range(start, 0, -1)`; מתקבל גם מימוש עם `while`), 7 נק׳ על זימון `countdown(5)` ופלט נכון. טעות נפוצה: `range(start, -1, -1)` — כולל גם את 0, שלא נדרש.

## 2 — הצגה, בשני סדרים · 20 נק׳

```python
def introduce(first, last):
    print("Hello,", first, last)


introduce("Noam", "Levi")
introduce("Levi", "Noam")
```

ניקוד: 10 נק׳ על פונקציה עם שני פרמטרים שמדפיסה אותם בסדר שהתקבל, 10 נק׳ על שני הזימונים (5 נק׳ כל אחד) עם הארגומנטים הפוכים, ותלמיד שמסביר/מבחין שהפלט התחלף. טעות נפוצה: לחשוב ששני הזימונים ייתנו את אותה תוצאה — הסדר קובע מי הולך ל-`first` ומי ל-`last`.

## 3 — משולש בכל גודל · 20 נק׳

```python
import turtle

def draw_triangle(size):
    for side in range(3):
        turtle.forward(size)
        turtle.left(120)


draw_triangle(50)
draw_triangle(100)
draw_triangle(150)
```

ניקוד: 10 נק׳ על פונקציה עם פרמטר `size` שמציירת משולש שווה-צלעות (שלוש פעמים: התקדמות ופנייה של 120 מעלות), 10 נק׳ על שלושת הזימונים בגדלים 50, 100, 150. טעות נפוצה: פנייה של 90 מעלות (זווית של ריבוע, לא משולש) או ציור של ארבע צלעות במקום שלוש.

## 4 — עלות כוללת · 20 נק׳

```python
def total_cost(quantity, price):
    return quantity * price


print(total_cost(3, 25))
cost = total_cost(4, 10)
print(cost)
```

ניקוד: 8 נק׳ על פונקציה עם שני פרמטרים שמחזירה (`return`) את המכפלה ולא מדפיסה בתוכה, 6 נק׳ על `print(total_cost(3, 25))` → 75, 6 נק׳ על אחסון `total_cost(4, 10)` במשתנה והדפסתו → 40. טעות נפוצה: הדפסה בתוך הפונקציה בלי `return` — אז `print(total_cost(...))` מחוץ לפונקציה מדפיס `None`.

## 5 — ציון כמילה · 25 נק׳

```python
def grade_level(score):
    if score >= 90:
        return "A"
    elif score >= 70:
        return "B"
    else:
        return "C"


print(grade_level(95))
print(grade_level(72))
print(grade_level(40))
```

ניקוד: 10 נק׳ על `if`/`elif`/`else` עם הגבולות הנכונים ושלוש פקודות `return`, 15 נק׳ על שלוש קריאות `print(...)` נכונות מחוץ לפונקציה (5 נק׳ כל אחת) → A, B, C. טעות נפוצה: `score > 90` במקום `score >= 90` — מחמיץ את הגבול 90 עצמו.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–3 הכי נגישות (פרמטר יחיד או שניים, בלי `return`). שאלות 4–5 דורשות הבחנה בין `print` ל-`return` ובין מסלולי `if`/`elif`/`else` — נקודת המבחן המרכזית של המעבדה הזו.
