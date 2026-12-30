# מפתח למורה · מעבדה: יחידה 3.2 — מהקלט לתוצאה: חישובים עם משתנים (100 נק׳, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-from-input-to-result-lab-he.docx`](../assessment/L02-from-input-to-result-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`) חדש, בפורמט הסטנדרטי של המעבדות ברפוזיטורי (ראו [`L01-comparisons-lab-key-he.md`](../../u4-conditional-execution/teacher/L01-comparisons-lab-key-he.md) ליחידה 4.1 כדוגמת ייחוס): אין מסגרות, טבלאות או זמן מודפס על דף התלמיד. תוכן מבוסס על [`L02-from-input-to-result-notes.md`](L02-from-input-to-result-notes.md) ועל דף הלימוד [`../lessons/L02-from-input-to-result.md`](../lessons/L02-from-input-to-result.md) (לא על קובצי ה-PDF הישנים להדפסה, שהם נכס אחר).

5 שאלות כתיבת-קוד חדש בלבד (אין תרגיל ניפוי באג) — קלט/המרה, ששת האופרטורים האריתמטיים, סדר פעולות, `//` ו-`%`. אין ערך "נכון" יחיד בשאלות שקולטות קלט מהתלמיד עצמו — בדקו את **מבנה הביטוי** ואת נכונות ההמרה, לא ערך ספציפי.

## 1 — סכום קנייה · 15 נק׳

```python
price = int(input("Price: "))
quantity = int(input("Quantity: "))
total = price * quantity
print("Total:", total)
```

ניקוד: 5 נק׳ על הגדרת `price` ו-`quantity` עם המרה למספר (`int` או `float`), 10 נק׳ על הביטוי `price * quantity` ו-`print`. טעות נפוצה: שכחת ההמרה (`int(input(...))`) — חישוב על טקסט גורם לשגיאה או לשרשור מחרוזות בטעות.

## 2 — ציון ממוצע · 20 נק׳

```python
score1 = int(input("Score 1: "))
score2 = int(input("Score 2: "))
average = (score1 + score2) / 2
print("Average:", average)
```

ניקוד: 5 נק׳ על הגדרת שני המשתנים עם המרה, 15 נק׳ על הביטוי `(score1 + score2) / 2` עם הסוגריים הנכונים ו-`print`. טעות נפוצה: `score1 + score2 / 2` בלי סוגריים — סדר הפעולות מחשב את החילוק לפני החיבור ונותן תוצאה שגויה.

## 3 — שקיות סוכריות · 25 נק׳

```python
candies = int(input("Candies: "))
bag_size = int(input("Bag size: "))
full_bags = candies // bag_size
left_over = candies % bag_size
print("Full bags:", full_bags)
print("Left over:", left_over)
```

ניקוד: 5 נק׳ על הגדרת `candies` ו-`bag_size` עם המרה, 10 נק׳ על `full_bags = candies // bag_size`, 10 נק׳ על `left_over = candies % bag_size` (כולל שתי שורות ה-`print`). טעות נפוצה: החלפת `//` ו-`%`, או שימוש ב-`/` הרגיל במקום `//`.

## 4 — שטח אריח ריבועי · 15 נק׳

```python
side = int(input("Side: "))
area = side ** 2
print("Area:", area)
```

ניקוד: 5 נק׳ על הגדרת `side` עם המרה, 10 נק׳ על `area = side ** 2` (לא `side * 2`) ו-`print`. טעות נפוצה: שימוש ב-`side * 2` במקום `side ** 2` — בלבול בין כפל בשתיים לחזקה שנייה.

## 5 — עודף בקופה · 25 נק׳

```python
paid = int(input("Paid: "))
price = int(input("Price: "))
quantity = int(input("Quantity: "))
change = paid - price * quantity
print("Change:", change)
```

ניקוד: 5 נק׳ על הגדרת שלושת המשתנים עם המרה, 20 נק׳ על הביטוי `paid - price * quantity` בסדר הפעולות הנכון (הכפל מחושב לפני החיסור) ו-`print`. קבלו גם משתנה ביניים (`cost = price * quantity` ואז `change = paid - cost`) — אותה תוצאה. טעות נפוצה: `(paid - price) * quantity` — סדר שגוי שמוביל לתוצאה שגויה.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~60, ממוצע ~82, מצטיין ~99. שאלה 1 הכי נגישה (אופרטור בודד). שאלות 2 ו-5 בודקות הבנת סדר פעולות באמת (סוגריים/סדר נכון) — נקודת המבחן המרכזית. שאלה 3 בודקת `//` מול `%`. שאלה 4 בודקת `**` מול `*`.
