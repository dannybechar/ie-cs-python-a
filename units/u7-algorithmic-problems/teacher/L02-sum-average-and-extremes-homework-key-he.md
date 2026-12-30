# מפתח למורה · שיעורי בית: יחידה 7.2 — צובר, מינימום ומקסימום (45 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-sum-average-and-extremes-homework-he.docx`](../assessment/L02-sum-average-and-extremes-homework-he.docx) · **לא להפיץ לתלמידים.**

קובץ Word (`.docx`) חדש, בנוי לפי תקן העיצוב הקבוע (ללא מסגרות/קווים/זמן מודפס, שאלת כתיבת-קוד-חדש בלבד, לביצוע בבית). שלוש שאלות, בתרחישים שונים מהמעבדה ([`L02-sum-average-and-extremes-lab-key-he.md`](L02-sum-average-and-extremes-lab-key-he.md)) אך באותה רמת קושי: צובר בודד, צובר עם סינון (`for`, לא `while`), ומינימום/מקסימום/ממוצע משולבים. תוכן מבוסס על [`Accumulators_Reference.py`](solutions/Accumulators_Reference.py).

כל שאלה היא תרחיש מילולי ← התלמיד כותב קוד צובר/קיצון משלו. אין ערך "נכון" יחיד למשתנה הנבחר; בדקו את **מבנה הצובר/הקיצון**, לא את שם המשתנה.

## 1 — מכירות השבוע · 15 נק׳

```python
total = 0
for i in range(6):
    amount = int(input("Sale: "))
    total = total + amount
print("Total:", total)
```

ניקוד: 5 נק׳ על אתחול `total = 0` לפני הלולאה, 10 נק׳ על העדכון `total = total + amount`. טעות נפוצה: אתחול בתוך הלולאה. ודאו שהתלמיד קיבל 705 עם (120, 95, 150, 80, 200, 60).

## 2 — צעדים יומיים תקינים · 15 נק׳

```python
valid_days = 0
total = 0
for i in range(5):
    steps = int(input("Steps: "))
    if steps > 0:
        valid_days = valid_days + 1
        total = total + steps
print("Valid days:", valid_days)
print("Total:", total)
```

ניקוד: 5 נק׳ על שני האתחולים, 10 נק׳ על הבדיקה `if steps > 0` לפני שני העדכונים, בלולאת `for` עם 5 סיבובים קבועים (**לא** `while` עם תנאי עצירה — יחידה 5.3 טרם נלמדה). טעות נפוצה: לעדכן את `total`/`valid_days` מחוץ ל-`if`. ודאו שהתלמיד קיבל 3 ימים, סך 13500 עם (4000, -200, 6500, 0, 3000).

## 3 — מחירים בחנות · 15 נק׳

```python
price = int(input("Price: "))
total = price
minimum = price
maximum = price
for i in range(4):
    price = int(input("Price: "))
    total = total + price
    if price < minimum:
        minimum = price
    if price > maximum:
        maximum = price
print("Average:", total / 5)
print("Cheapest:", minimum)
print("Priciest:", maximum)
```

ניקוד: 5 נק׳ על קליטת המחיר הראשון לפני הלולאה ואתחול נכון של `total`/`minimum`/`maximum` בו (לא ב-0), 5 נק׳ על שני ה-`if` הנפרדים (לא `elif`), 5 נק׳ על חישוב ממוצע נכון (`total / 5`, לא `/4`). טעות נפוצה: אתחול המינימום/המקסימום ב-0 במקום בערך הראשון. ודאו שהתלמיד קיבל ממוצע `66.0`, זול `30`, יקר `120`, עם (45, 120, 30, 75, 60).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~25, ממוצע ~35, מצטיין ~45 (מתוך 45). שאלה 1 הכי נגישה (צובר בודד). שאלה 2 מוסיפה סינון עם `for` בלבד. שאלה 3 היא השילוב המלא (ממוצע + מינימום + מקסימום) — נקודת המבחן המרכזית של שיעורי הבית.
