# מפתח למורה · שיעורי בית: יחידה 3.2 — מהקלט לתוצאה: חישובים עם משתנים (55 נק׳, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-from-input-to-result-homework-he.docx`](../assessment/L02-from-input-to-result-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`) חדש, לביצוע בבית (ללא מעורבות המחשב בכיתה) — אותו פורמט ואותה פילוסופיית ניקוד כמו [`L02-from-input-to-result-lab-key-he.md`](L02-from-input-to-result-lab-key-he.md). 3 שאלות כתיבת-קוד חדש בלבד, מתוך אותו תחום תוכן (קלט/המרה, אופרטורים אריתמטיים, `//`, `%`), בתרחישים שונים מהמעבדה.

## 1 — דמי נסיעה במונית · 15 נק׳

```python
distance = int(input("Distance: "))
rate = int(input("Rate: "))
fare = distance * rate
print("Fare:", fare)
```

ניקוד: 5 נק׳ על הגדרת `distance` ו-`rate` עם המרה, 10 נק׳ על `fare = distance * rate` ו-`print`.

## 2 — ממוצע שלוש בחינות · 20 נק׳

```python
score1 = int(input("Score 1: "))
score2 = int(input("Score 2: "))
score3 = int(input("Score 3: "))
average = (score1 + score2 + score3) / 3
print("Average:", average)
```

ניקוד: 5 נק׳ על הגדרת שלושת המשתנים עם המרה, 15 נק׳ על הביטוי `(score1 + score2 + score3) / 3` עם הסוגריים הנכונים ו-`print`. טעות נפוצה: חילוק רק הציון האחרון ב-3 בלי סוגריים סביב הסכום כולו.

## 3 — קופסאות עפרונות · 20 נק׳

```python
pencils = int(input("Pencils: "))
box_size = int(input("Box size: "))
full_boxes = pencils // box_size
left_over = pencils % box_size
print("Full boxes:", full_boxes)
print("Left over:", left_over)
```

ניקוד: 5 נק׳ על הגדרת `pencils` ו-`box_size` עם המרה, 15 נק׳ על שתי השורות `//` ו-`%` יחד עם ה-`print`. טעות נפוצה: החלפת `//` ו-`%`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~35, ממוצע ~45, מצטיין ~55. שאלה 1 הכי נגישה. שאלה 2 בודקת סוגריים נכונים סביב סכום לפני חילוק. שאלה 3 בודקת `//` מול `%` בתרחיש חדש.
