# מפתח למורה · מעבדה: יחידה 2.2 — העט של הצב: צבע, עובי וחותמות (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-pen-appearance-and-stamps-lab-he.docx`](../assessment/L02-pen-appearance-and-stamps-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד-שניים. תוכן מבוסס על [`L02-pen-appearance-and-stamps.md`](../lessons/L02-pen-appearance-and-stamps.md), [`L02-pen-appearance-and-stamps-notes.md`](L02-pen-appearance-and-stamps-notes.md) ועל [`TurtlePenStamp_Reference.py`](solutions/TurtlePenStamp_Reference.py). בניגוד ל-2.1, **כאן כן מבקשים פונקציה חדשה בכל שאלה** — זה בדיוק תבנית השיעור עצמו ("כל משימה נכתבת כפונקציה משלה... בכל פעם מפעילים רק משימה אחת"), ופונקציות ללא פרמטרים כבר נלמדו ביחידה 1; זה אינו "def חדש לפני יחידה 8" אלא המשך ישיר של מה שהשיעור הזה עצמו מלמד ודורש. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — קו עבה · 20 נק׳

```python
# A thick purple line
def thick_line():
    turtle.pensize(6)
    turtle.pencolor("purple")
    turtle.forward(80)

thick_line()
```

ניקוד: 10 נק׳ על `def thick_line():` עם שתי ההגדרות (`pensize(6)`, `pencolor("purple")`) **לפני** ה-`forward`, 10 נק׳ על זימון `thick_line()` יחיד ופעיל. טעות נפוצה: לקבוע את הצבע/עובי אחרי ה-`forward` — הקו יישאר בצבע/עובי ברירת המחדל.

## 2 — פער אחד באמצע · 20 נק׳

```python
# A line with one gap in the middle
def gap_line():
    turtle.forward(40)
    turtle.penup()
    turtle.forward(20)
    turtle.pendown()
    turtle.forward(40)

gap_line()
```

ניקוד: 10 נק׳ על הסדר הנכון `forward` → `penup` → `forward` → `pendown` → `forward`, 10 נק׳ על הערכים (40, 20, 40). טעות נפוצה: לשכוח את ה-`pendown()` השני — אז הקו השני לא יצויר כלל (בדיוק כמו אתגר הניפוי שבכיתה).

## 3 — שתי חותמות · 20 נק׳

```python
# Two circle stamps, 60 apart
def two_stamps():
    turtle.shape("circle")
    turtle.penup()
    turtle.stamp()
    turtle.forward(60)
    turtle.stamp()
    turtle.hideturtle()

two_stamps()
```

ניקוד: 10 נק׳ על `shape("circle")` ו-`penup()` לפני החותמת הראשונה, 10 נק׳ על שתי קריאות ל-`stamp()` עם `forward(60)` ביניהן, ו-`hideturtle()` בסוף. טעות נפוצה: לשכוח `penup()` — אז בין שתי החותמות יופיע גם קו.

## 4 — משולש צבעוני · 20 נק׳

```python
# An equilateral triangle, each side a different color
def color_triangle():
    turtle.pencolor("red")
    turtle.forward(80)
    turtle.left(120)
    turtle.pencolor("blue")
    turtle.forward(80)
    turtle.left(120)
    turtle.pencolor("green")
    turtle.forward(80)
    turtle.left(120)

color_triangle()
```

ניקוד: 10 נק׳ על צלע 80 ופנייה של 120° (כמו ב-2.1), 10 נק׳ על `pencolor(...)` עם לפחות שלושה צבעים שונים, כל אחד **לפני** ה-`forward` של אותה צלע. טעות נפוצה: לשנות את הצבע אחרי ה-`forward` — הצלע תצויר עדיין בצבע הקודם.

## 5 — מעדכנים ומאחזרים · 20 נק׳

```python
# Update pensize, then read it back
def check_size():
    print(turtle.pensize())
    turtle.pensize(10)
    print(turtle.pensize())

check_size()
```

פלט צפוי בחלון Shell (ריצה טרייה, עובי ברירת מחדל 1):

```text
1
10
```

ניקוד: 10 נק׳ על הקוד (שני `print(turtle.pensize())` עם `pensize(10)` ביניהם), 10 נק׳ על תחזית כתובה נכונה של שתי השורות **לפני** ההרצה. טעות נפוצה: לנחש שה-`print` הראשון כבר יראה 10 (בלבול בין סדר הפקודות).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~60, ממוצע ~82, מצטיין ~100. שאלות 1, 4 ו-5 בודקות את אותה נקודת מבחן מרכזית — סדר הפקודות (צבע/עובי/`pensize` לפני הפעולה שמושפעת מהם) — משלוש זוויות שונות.
