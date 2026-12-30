# מפתח למורה · שיעורי בית: יחידה 9.2 — לוחצים על הצב (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-click-the-turtle-homework-he.docx`](../assessment/L02-click-the-turtle-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L02-click-the-turtle-notes.md`](L02-click-the-turtle-notes.md)) ועל [`TurtleClick_Reference.py`](solutions/TurtleClick_Reference.py), בתרחישים שונים מהמעבדה ([`L02-click-the-turtle-lab-key-he.md`](L02-click-the-turtle-lab-key-he.md)). כל שאלה היא פונקציית תגובה חדשה (או תרגום שלה) — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — מתקדמים בלחיצות · 30 נק׳

```python
import turtle

moves = 0


def step_forward(x, y):
    global moves
    if moves < 5:
        turtle.forward(40)
        moves = moves + 1
        if moves == 5:
            print("Arrived")


turtle.shape("turtle")
turtle.onclick(step_forward)
turtle.done()
```

ניקוד: 5 נק׳ על `moves = 0` מחוץ לפונקציה, 10 נק׳ על `if moves < 5:` שעוטף את כל התזוזה (כולל ההדפסה), 10 נק׳ על `turtle.forward(40)` ו-`moves = moves + 1` בתוך התנאי, 5 נק׳ על הדפסת `Arrived` פעם אחת בדיוק, כש-`moves` מגיע ל-5. טעות נפוצה: בדיקת `moves == 5` לפני ההתקדמות (ולא אחריה) — מדלגת על התזוזה החמישית, או מדפיסה `Arrived` בלחיצה הלא נכונה.

## 2 — צורה מתחלפת · 30 נק׳

```python
import turtle

current_shape = "turtle"


def toggle_shape(x, y):
    global current_shape
    if current_shape == "turtle":
        current_shape = "circle"
    else:
        current_shape = "turtle"
    turtle.shape(current_shape)


turtle.shape(current_shape)
turtle.onclick(toggle_shape)
turtle.done()
```

ניקוד: 5 נק׳ על `current_shape = "turtle"` מחוץ לפונקציה, 10 נק׳ על `global current_shape`, 10 נק׳ על ה-`if`/`else` שמחליף בין "turtle" ל-"circle", 5 נק׳ על `turtle.shape(current_shape)` בתוך הפונקציה. טעות נפוצה: קריאה ל-`turtle.shape("circle")` עם מחרוזת קבועה במקום `turtle.shape(current_shape)` — לא יתחלף בחזרה בלחיצה הבאה.

## 3 — גודל בסגנון הבחינה (אתגר) · 30 נק׳

```python
import turtle

wn = turtle.Screen()
player = turtle.Turtle()
big = False


def toggle_size(x, y):
    global big
    big = not big
    if big:
        player.shapesize(3)
    else:
        player.shapesize(1)


player.shape("turtle")
player.onclick(toggle_size)
wn.mainloop()
```

ניקוד: 5 נק׳ על `wn = turtle.Screen()` ו-`player = turtle.Turtle()` בתחילת התוכנית, 15 נק׳ על `player.shapesize(...)` בתוך הפונקציה במקום `turtle.shapesize(...)`, 5 נק׳ על `player.onclick(toggle_size)`, 5 נק׳ על `wn.mainloop()` בסוף. טעות נפוצה: השארת קריאה אחת בסגנון המודול (למשל `turtle.shapesize` במקום `player.shapesize`) תוך שינוי שאר השורות בלבד.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~57, ממוצע ~79, מצטיין ~98. שאלות 1–2 בונות toggle/מונה חדשים בתרחיש שונה מהמעבדה. שאלה 3 חוזרת על תרגום סגנון המודול לסגנון עצמים (כמו שאלה 4 במעבדה), הפעם על `toggle_size` במקום `toggle_color` — אותה נקודת מבחן, תרגיל שונה.
