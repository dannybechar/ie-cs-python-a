# מפתח למורה · מעבדה: תוספת ליחידה 2 — קואורדינטות וכתיבה בסגנון המבחן (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-coordinates-and-exam-notation-lab-he.docx`](../assessment/L04-coordinates-and-exam-notation-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`). תוכן מבוסס על [`L04-coordinates-and-exam-notation-notes.md`](L04-coordinates-and-exam-notation-notes.md) ועל [`Coordinates_Reference.py`](solutions/Coordinates_Reference.py) / [`ExamDialect_Reference.py`](solutions/ExamDialect_Reference.py). שאלות 1–3 בתחום הקואורדינטות (`goto`, `setx`, `sety`, `penup`/`pendown` לקפיצה); שאלות 4–5 בתרגיל התרגום בין כתיבת הכיתה לכתיבת המבחן. אין משתנים (נלמד ביחידה 3), אין `setheading`/`xcor`/`ycor`/`distance`.

**הניקוד אינו מודפס על דף התלמיד.**

## 1 — קפיצה וציור בצבע · 20 נק׳

```python
turtle.pencolor("red")
turtle.penup()
turtle.goto(-100, 60)
turtle.pendown()
turtle.goto(100, 60)
```

ניקוד: 5 נק׳ על `pencolor("red")`, 10 נק׳ על סדר נכון `penup → goto → pendown`, 5 נק׳ על קו שמצויר אל (100, 60). טעות נפוצה: לקרוא ל-`goto` לפני `pendown()` ואז לשים את `pendown()` באמצע — הקו הראשון (הקפיצה) ייצויר בטעות.

## 2 — ריבוע עם setx ו-sety בלבד · 20 נק׳

```python
turtle.setx(90)
turtle.sety(90)
turtle.setx(0)
turtle.sety(0)
```

ניקוד: 10 נק׳ על שימוש אך ורק ב-`setx`/`sety` (לא `forward`/`left`/`right`), 10 נק׳ על ארבע הפקודות שסוגרות את הריבוע חזרה ל-(0, 0). טעות נפוצה: לשנות את אותו ציר פעמיים ברצף (`setx` פעמיים) במקום להחליף בין x ל-y.

## 3 — ריבוע ברביע 4 · 20 נק׳

```python
turtle.penup()
turtle.goto(120, -50)
turtle.pendown()
turtle.forward(80)
turtle.left(90)
turtle.forward(80)
turtle.left(90)
turtle.forward(80)
turtle.left(90)
turtle.forward(80)
turtle.left(90)
```

ניקוד: 10 נק׳ על קפיצה נכונה ל-(120, ‑50) עם `penup`/`pendown`, 10 נק׳ על ריבוע תקין בעזרת `forward`/`left` (או `right`) בלבד. בדקו שארבע הפינות נשארות עם x חיובי ו-y שלילי (רביע 4) — אם התלמיד התחיל מהפינה הלא נכונה או פנה לכיוון הלא נכון, חלק מהריבוע עלול "לברוח" לרביע אחר.

## 4 — מכיתה למבחן · 20 נק׳

```python
wn = turtle.Screen()
pen = turtle.Turtle()
pen.forward(90)
pen.left(90)
pen.pencolor("blue")
pen.forward(40)
wn.mainloop()
```

ניקוד: 6 נק׳ על `wn = turtle.Screen()` ו-`pen = turtle.Turtle()`, 10 נק׳ על תרגום נכון של שלוש הפקודות (`pen.forward`, `pen.left`, `pen.pencolor`), 4 נק׳ על `wn.mainloop()` בסוף במקום `turtle.done()`. טעות נפוצה: לערבב `turtle.forward(90)` ו-`pen.left(90)` באותה תוכנית — סגנון אחד בלבד בכל קובץ.

## 5 — מהמבחן לכיתה · 20 נק׳

```python
turtle.forward(70)
turtle.right(120)
turtle.forward(70)
```

ניקוד: 10 נק׳ על תרגום `pen.fd` ל-`turtle.forward` ו-`pen.rt` ל-`turtle.right` (שמות ארוכים), 10 נק׳ על שמירה על אותם ערכים מספריים (70, 120) וסדר הפקודות. טעות נפוצה: לתרגם `rt` כ-`left` במקום `right`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~62, ממוצע ~84, מצטיין ~100. שאלות 1–3 (קואורדינטות) נגישות יותר מכיוון שהן המשך ישיר של הדמואים בכיתה. שאלות 4–5 (תרגום) הן נקודת המבחן המרכזית — בודקות שהתלמיד מבין ששתי הכתיבות מתארות את אותו צב ואת אותן פקודות.
