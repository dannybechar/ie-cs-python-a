# מפתח למורה · שיעורי בית: יחידה 5.3 — לולאת while (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-until-the-job-is-done-homework-he.docx`](../assessment/L03-until-the-job-is-done-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L03-until-the-job-is-done-notes.md`](L03-until-the-job-is-done-notes.md)) ועל [`While_Reference.py`](solutions/While_Reference.py), בתרחישים שונים מהמעבדה ([`L03-until-the-job-is-done-lab-key-he.md`](L03-until-the-job-is-done-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — ספירה עולה עד תקרה · 25 נק׳

```python
def count_up():
    limit = int(input("Limit: "))
    number = 1
    while number <= limit:
        print(number)
        number = number + 1
```

ניקוד: 10 נק׳ על `number = 1` לפני הלולאה ותנאי `while number <= limit`, 15 נק׳ על הדפסה ועדכון נכונים בתוך הגוף (`number = number + 1`, מתקבל גם `+= 1`). עם limit=5: `1 2 3 4 5`. טעות נפוצה: להתחיל מ-0 (מדפיס מספר אחד נוסף, 0 עד 5), או לבדוק `number < limit` (מחסיר את limit עצמו).

## 2 — סכום עד 999 · 30 נק׳

```python
def sum_until_999():
    total = 0
    grade = int(input("Grade: "))
    while grade != 999:
        total = total + grade
        grade = int(input("Grade: "))
    print("Total:", total)
```

ניקוד: 5 נק׳ על `total = 0` לפני הלולאה, 10 נק׳ על תנאי `while grade != 999`, 15 נק׳ על צבירה וקריאה חוזרת בתוך הגוף. עם 80, 95, 70, 999: `Total: 245`. טעות נפוצה: לצבור גם את 999 (קוראים את הערך החדש לפני בדיקת התנאי, במקום אחרי) — 999 הוא משפט הבלימה ולא חלק מהציונים.

## 3 — מלאי במחסן · 35 נק׳

```python
def warehouse_orders():
    stock = 500
    orders = 0
    while stock >= 60:
        orders = orders + 1
        stock = stock - 60
        print("Order", orders, "- stock left:", stock)
    print("Orders:", orders)
```

ניקוד: 5 נק׳ על `stock = 500` ו-`orders = 0` לפני הלולאה, 10 נק׳ על תנאי `while stock >= 60` (הסיום תלוי במשתנה), 20 נק׳ על עדכון שני המשתנים בתוך הגוף והדפסה בכל הזמנה. עם 500 יחידות ו-60 להזמנה: 8 הזמנות (440, 380, 320, 260, 200, 140, 80, 20), ואז 20 < 60 עוצר. `Orders: 8`. טעות נפוצה: לבדוק את התנאי אחרי ההורדה (מבצע הזמנה נוספת עם מלאי שלילי).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~52, ממוצע ~76, מצטיין ~97. שאלה 1 הכי נגישה. שאלה 2 מתרגלת משפט בלימה בערך חדש (999 במקום 0) — חשוב לוודא שהתלמיד לא צובר את ערך הבלימה עצמו. שאלה 3 מקבילה ל-`printer_jobs()` מהמעבדה, בתרחיש חדש — הסיום תלוי במשתנה, לא במספר סבבים ידוע מראש.
