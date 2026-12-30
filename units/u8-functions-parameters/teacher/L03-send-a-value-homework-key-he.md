# מפתח למורה · שיעורי בית: יחידה 8.3 — שולחים ערך: פרמטרים וארגומנטים (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-send-a-value-homework-he.docx`](../assessment/L03-send-a-value-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L03-send-a-value-notes.md`](L03-send-a-value-notes.md)) ועל [`Parameters_Reference.py`](solutions/Parameters_Reference.py), בתרחישים שונים מהמעבדה ([`L03-send-a-value-lab-key-he.md`](L03-send-a-value-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** `return` כאן קליל: ערך פשוט יחיד, ב-`print(...)` או במשתנה.

## 1 — כפולות · 25 נק׳

```python
def print_multiples(number):
    for i in range(1, 6):
        print(number * i)


print_multiples(3)
```

ניקוד: 15 נק׳ על פונקציה עם פרמטר `number` ולולאה שמדפיסה את חמש הכפולות הראשונות (`range(1, 6)`, הכפלה ב-`i`), 10 נק׳ על זימון `print_multiples(3)` ופלט נכון. טעות נפוצה: `range(5)` נותן 0–4, כך שהכפולה הראשונה יוצאת 0 במקום `number` עצמו.

## 2 — הפרש, בשני סדרים · 30 נק׳

```python
def difference(a, b):
    return a - b


print(difference(10, 3))
print(difference(3, 10))
```

ניקוד: 15 נק׳ על פונקציה עם שני פרמטרים שמחזירה (`return`) את ההפרש ולא מדפיסה בתוכה, 15 נק׳ על שתי קריאות `print(...)` נכונות (7–8 נק׳ כל אחת) → 7 ו-‎-7. טעות נפוצה: `return b - a` (הפוך), או הדפסה בתוך הפונקציה בלי `return`.

## 3 — מחיר כרטיס לפי גיל · 35 נק׳

```python
def ticket_price(age):
    if age < 3:
        return 0
    elif age <= 12:
        return 10
    else:
        return 18


print(ticket_price(2))
print(ticket_price(10))
print(ticket_price(30))
```

ניקוד: 15 נק׳ על `if`/`elif`/`else` עם הגבולות הנכונים ושלוש פקודות `return`, 20 נק׳ על שלוש קריאות `print(...)` נכונות מחוץ לפונקציה → 0, 10, 18. טעות נפוצה: `age < 12` במקום `age <= 12` — מחמיץ את גיל 12 עצמו (יוצא 18 במקום 10).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה (פרמטר יחיד, בלי `return`). שאלות 2–3 דורשות הבחנה בין `print` ל-`return`, ובין סדר ארגומנטים / גבולות `if`/`elif`/`else`.
