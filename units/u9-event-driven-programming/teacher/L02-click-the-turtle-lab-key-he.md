# מפתח למורה · מעבדה: יחידה 9.2 — לוחצים על הצב (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-click-the-turtle-lab-he.docx`](../assessment/L02-click-the-turtle-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L02-click-the-turtle-notes.md`](L02-click-the-turtle-notes.md)) ועל [`TurtleClick_Reference.py`](solutions/TurtleClick_Reference.py). כל שאלה היא פונקציית תגובה חדשה (או תרגום שלה) שהתלמיד כותב ובודק על ידי לחיצה על הצב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** הפגישה הזאת (30 במאי 2027) מאוחדת עם 9.1 הקצרה; 9.2 מקבלת את רוב זמן הכיתה, והמעבדה כאן נשארת בעומק המלא הרגיל — ראו `course-map.md` לטבלת המיפוי שלאחר הבחינה. `turtle.onscreenclick`, מקלדת וטיימר אינם נלמדים עדיין ואינם מופיעים כאן.

## 1 — צבע מתחלף · 20 נק׳

```python
import turtle

current = "blue"


def toggle_color(x, y):
    global current
    if current == "blue":
        current = "orange"
    else:
        current = "blue"
    turtle.color(current)


turtle.shape("turtle")
turtle.color(current)
turtle.onclick(toggle_color)
turtle.done()
```

ניקוד: 5 נק׳ על `current = "blue"` מחוץ לפונקציה, 5 נק׳ על `global current` בתוך הפונקציה, 5 נק׳ על ה-`if`/`else` שמחליף בין "blue" ל-"orange", 5 נק׳ על `turtle.color(current)` בתוך הפונקציה. סדר הצבעים אחרי שלוש לחיצות: orange, blue, orange. טעות נפוצה: שכחת `global current` — `UnboundLocalError` בלחיצה הראשונה.

## 2 — גודל מתחלף · 20 נק׳

```python
import turtle

big = False


def toggle_size(x, y):
    global big
    big = not big
    if big:
        turtle.shapesize(3)
    else:
        turtle.shapesize(1)


turtle.shape("turtle")
turtle.onclick(toggle_size)
turtle.done()
```

ניקוד: 5 נק׳ על `big = False` מחוץ לפונקציה, 5 נק׳ על `global big`, 5 נק׳ על `big = not big`, 5 נק׳ על ה-`if`/`else` עם `shapesize(3)`/`shapesize(1)`. טעות נפוצה: `big = True` בכל לחיצה (במקום `not big`) — הצב רק גדל ולא חוזר להיות קטן.

## 3 — לחיצה זוגית או אי-זוגית · 20 נק׳

```python
import turtle

click_count = 0


def click_parity(x, y):
    global click_count
    if click_count % 2 == 0:
        print("Even click")
    else:
        print("Odd click")
    click_count = click_count + 1


turtle.shape("turtle")
turtle.onclick(click_parity)
turtle.done()
```

ניקוד: 5 נק׳ על `click_count = 0` מחוץ לפונקציה, 5 נק׳ על `global click_count`, 5 נק׳ על `click_count % 2 == 0`, 5 נק׳ על הגדלת `click_count` ב-1 **אחרי** הבדיקה וההדפסה. סדר הפלט משלוש לחיצות: Even click, Odd click, Even click. טעות נפוצה: הגדלת `click_count` **לפני** הבדיקה — הופך את הסדר (Odd click תחילה).

## 4 — בסגנון הבחינה · 20 נק׳

```python
import turtle

wn = turtle.Screen()
player = turtle.Turtle()
current = "blue"


def toggle_color(x, y):
    global current
    if current == "blue":
        current = "orange"
    else:
        current = "blue"
    player.color(current)


player.shape("turtle")
player.color(current)
player.onclick(toggle_color)
wn.mainloop()
```

ניקוד: 5 נק׳ על `wn = turtle.Screen()` ו-`player = turtle.Turtle()` בתחילת התוכנית, 5 נק׳ על `player.color(...)` בתוך הפונקציה במקום `turtle.color(...)`, 5 נק׳ על `player.onclick(toggle_color)`, 5 נק׳ על `wn.mainloop()` בסוף במקום `turtle.done()`. טעות נפוצה: השארת `turtle.onclick(...)` או `turtle.done()` מהסגנון המקורי — שתי השורות חייבות לעבור לכתיבת עצמים.

## 5 — צבע וגודל ביחד (אתגר) · 20 נק׳

```python
import turtle

current = "blue"
big = False


def toggle_both(x, y):
    global current, big
    if current == "blue":
        current = "orange"
    else:
        current = "blue"
    turtle.color(current)
    big = not big
    if big:
        turtle.shapesize(3)
    else:
        turtle.shapesize(1)


turtle.shape("turtle")
turtle.color(current)
turtle.onclick(toggle_both)
turtle.done()
```

ניקוד: 5 נק׳ על שני משתני `global` באותה פונקציה (`global current, big`, או שתי שורות `global` נפרדות), 10 נק׳ על ביצוע שתי ההחלפות (צבע וגודל) באותה קריאה, 5 נק׳ על קריאה נכונה ל-`turtle.color` וגם ל-`turtle.shapesize`. טעות נפוצה: עדכון רק אחד משני המשתנים, או שכחת `global` לאחד מהם בלבד.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~58, ממוצע ~80, מצטיין ~99. שאלות 1–3 בונות זו על זו (toggle עם משתנה אחד, ואז תנאי עם `%`). שאלה 4 היא נקודת המבחן המרכזית לקראת הבחינה (תרגום סגנון מודול לסגנון עצמים). שאלה 5 משלבת שני משתני `global` באותה פונקציה — הכי מאתגרת.
