# מפתח למורה · שיעורי בית: יחידה 2.3 — אתגר גאומטריה (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-geometry-challenge-homework-he.docx`](../assessment/L03-geometry-challenge-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`). המשך ישיר של [`L03-geometry-challenge-lab-key-he.md`](L03-geometry-challenge-lab-key-he.md) — אותו תחום תוכן, מספרים שונים. מבוסס על [`L03-geometry-challenge-notes.md`](L03-geometry-challenge-notes.md) ו-[`GeometryAssessment_Reference.py`](solutions/GeometryAssessment_Reference.py).

**הניקוד אינו מודפס על דף התלמיד.**

## 1 — ריבוע בצלע 60 · 35 נק׳

```python
turtle.forward(60)
turtle.right(90)
turtle.forward(60)
turtle.right(90)
turtle.forward(60)
turtle.right(90)
turtle.forward(60)
turtle.right(90)
```

(גרסה שקולה עם `left(90)` מתקבלת.) ניקוד: 15 נק׳ על בדיוק 8 הוראות, 15 נק׳ על ארבע הפניות העקביות של 90°, 5 נק׳ על סגירה וכיוון סופי נכונים.

## 2 — מלבן 80×30 עם הערה · 35 נק׳

```python
# Draw an 80 by 30 rectangle
turtle.forward(80)
turtle.right(90)
turtle.forward(30)
turtle.right(90)
turtle.forward(80)
turtle.right(90)
turtle.forward(30)
turtle.right(90)
```

ניקוד: 15 נק׳ על תבנית המרחקים 80‏/30‏/80‏/30, 15 נק׳ על סגירה נכונה, 5 נק׳ על שורת ההערה. טעות נפוצה: ארבע צלעות שוות במקום שתי זוגות של צלעות נגדיות.

## 3 — חותמת, עט מורם וכיוון סיום · 30 נק׳

```python
turtle.stamp()
turtle.forward(40)
turtle.right(90)
turtle.penup()
turtle.forward(25)
turtle.pendown()
turtle.forward(40)
```

הצב מסיים כשהוא פונה ימינה (90° מכיוון ההתחלה) — כי אחרי המקטע השני אין פנייה נוספת. ניקוד: 10 נק׳ על `stamp()` וסדר נכון של `penup`/`pendown`, 10 נק׳ על הקוד המלא, 10 נק׳ על תשובה נכונה לשאלת הכיוון. טעות נפוצה: לחשוב שהצב "מסתובב בחזרה" כי שני הקווים האחרונים מצוירים לאותו כיוון — אין כאן פנייה שנייה בתרגיל זה.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~65, ממוצע ~85, מצטיין ~100. שאלה 3 היא נקודת המבחן המרכזית — דורשת מעקב מדויק אחר מצב העט והכיוון, לא רק שרטוט חוזר.
