# מפתח למורה · שיעורי בית: יחידה 2.2 — העט של הצב: צבע, עובי וחותמות (60 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-pen-appearance-and-stamps-homework-he.docx`](../assessment/L02-pen-appearance-and-stamps-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על [`L02-pen-appearance-and-stamps.md`](../lessons/L02-pen-appearance-and-stamps.md) ו-[`L02-pen-appearance-and-stamps-notes.md`](L02-pen-appearance-and-stamps-notes.md). כל שאלה מבקשת פונקציה חדשה, כמו בכיתה. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — ריבוע מחותמות · 20 נק׳

```python
# A 60x60 square made of stamps at its corners only
def square_stamps():
    turtle.shape("circle")
    turtle.penup()
    turtle.stamp()
    turtle.forward(60)
    turtle.stamp()
    turtle.right(90)
    turtle.forward(60)
    turtle.stamp()
    turtle.right(90)
    turtle.forward(60)
    turtle.stamp()
    turtle.hideturtle()

square_stamps()
```

ניקוד: 10 נק׳ על `penup()` לפני החותמת הראשונה ונשאר למעלה לאורך כל הפונקציה (אין קווים בין החותמות), 10 נק׳ על ארבע חותמות בפינות ריבוע 60 על 60 (שלוש פניות `right(90)`/`left(90)` בין הצלעות). טעות נפוצה: להוריד את העט (`pendown`) בטעות — אז יופיעו קווים בין החותמות, בניגוד לדרישה.

## 2 — מדק לעבה · 20 נק׳

```python
# Thin line then thick line, same length
def thin_to_thick():
    turtle.pensize(1)
    turtle.forward(60)
    turtle.penup()
    turtle.forward(20)
    turtle.pendown()
    turtle.pensize(10)
    turtle.forward(60)

thin_to_thick()
```

ניקוד: 10 נק׳ על `pensize(1)` לפני הקו הראשון ו-`pensize(10)` לפני הקו השני (מותר גם בלי להזיז את הצב בין הקווים — זו הרחבה סבירה, לא דרישה), 10 נק׳ על הערה שמסבירה את ההבדל בעובי בין שני הקווים. טעות נפוצה: לקבוע את העובי פעם אחת בלבד ולצייר שני קווים זהים.

## 3 — מסתתר ומופיע · 20 נק׳

```python
# Hidden turtle still draws
def hide_and_seek():
    turtle.showturtle()
    turtle.forward(50)
    turtle.hideturtle()
    turtle.forward(50)
    turtle.showturtle()

hide_and_seek()
```

התשובה הכתובה הנכונה: **כן**, הקו השני כן ייראה על המסך, למרות שהצב מוסתר בזמן ציורו — `hideturtle()` מסתיר רק את הסמן (הצורה של הצב), לא משפיע על הציור עצמו. ניקוד: 10 נק׳ על הקוד (סדר `showturtle`/`forward`/`hideturtle`/`forward`/`showturtle` נכון), 10 נק׳ על התחזית הכתובה הנכונה עם הסבר. טעות נפוצה: לכתוב שהקו השני "לא יצויר" כי "אי אפשר לראות את הצב" — בלבול בין הסתרת הסמן לבין הפסקת הציור (זו בדיוק טעות הנפוצה שהשיעור מתעד).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~36, ממוצע ~50, מצטיין ~60. שאלה 3 בודקת ישירות את תפיסת-השגיאה המרכזית של היחידה: "צב מוסתר מוחק את מה שהוא צייר" — אינה נכונה.
