# מפתח למורה · מעבדה: יחידה 9.4 — נוהגים עם החצים: אירועי מקלדת (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-drive-with-the-arrows-lab-he.docx`](../assessment/L04-drive-with-the-arrows-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L04-drive-with-the-arrows-notes.md`](L04-drive-with-the-arrows-notes.md)) ועל [`Keys_Reference.py`](solutions/Keys_Reference.py), בתרחישים חדשים ושונים מהמשימות בתוך מפגש הכיתה. כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** פונקציות מותרות (יחידה 9 אחרי יחידה 8); `while`, לולאות מקוננות ומספרים אקראיים אינם נלמדים עדיין.

## 1 — חימום: שני כיוונים · 15 נק׳

```python
def go_up():
    turtle.sety(turtle.ycor() + 15)


def go_down():
    turtle.sety(turtle.ycor() - 15)


turtle.listen()
turtle.onkey(go_up, "Up")
turtle.onkey(go_down, "Down")
```

ניקוד: 8 נק׳ על שתי הפונקציות בלי פרמטרים (מקש לא שולח `x`, `y`), 7 נק׳ על `turtle.listen()` וחיבור שני המקשים. טעות נפוצה: `def go_up(x, y):` — מעתיקים את תבנית פונקציית הלחיצה בטעות.

## 2 — ימינה ושמאלה עם גבול · 20 נק׳

```python
def go_left():
    new_x = turtle.xcor() - 15
    if new_x >= -150:
        turtle.setx(new_x)


def go_right():
    new_x = turtle.xcor() + 15
    if new_x <= 150:
        turtle.setx(new_x)


turtle.onkey(go_left, "Left")
turtle.onkey(go_right, "Right")
```

ניקוד: 6 נק׳ על חישוב `new_x` לפני התזוזה (לא תזוזה ישירה), 7 נק׳ על תנאי הגבול הנכון בכל צד (`>= -150`, `<= 150`), 7 נק׳ על `turtle.setx(new_x)` בתוך ה-`if`. טעות נפוצה: `turtle.setx(turtle.xcor() - 15)` קודם, ובדיקת הגבול רק אחרי — הצב כבר יצא מהגבול לרגע.

## 3 — מחליפים צורה ברווח · 20 נק׳

```python
is_turtle = True


def toggle_shape():
    global is_turtle
    is_turtle = not is_turtle
    if is_turtle:
        turtle.shape("turtle")
    else:
        turtle.shape("circle")


turtle.onkey(toggle_shape, "space")
```

ניקוד: 8 נק׳ על משתנה בוליאני גלובלי ועל `is_turtle = not is_turtle`, 8 נק׳ על `turtle.shape(...)` לפי הערך החדש, 4 נק׳ על חיבור למקש `"space"`. טעות נפוצה: שכחת `global` — השורה `is_turtle = not is_turtle` יוצרת משתנה מקומי חדש ולא משנה את הגלובלי.

## 4 — סופרים לחיצות על מקש · 20 נק׳

```python
presses = 0


def count_presses():
    global presses
    if presses < 5:
        presses = presses + 1
        print(presses)
    else:
        print("Max reached")


turtle.onkey(count_presses, "p")
```

ניקוד: 8 נק׳ על `global presses` ומונה שמתחיל ב-0, 8 נק׳ על ההעלאה וההדפסה כשקטן מ-5, 4 נק׳ על `Max reached` מהלחיצה השישית ואילך. טעות נפוצה: בדיקת `presses <= 5` (אז מודפס גם 6), או הדפסת המונה *לפני* ההעלאה (מתחיל מ-0 במקום מ-1).

## 5 — בסגנון הבחינה (אתגר) · 25 נק׳

```python
screen = turtle.Screen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.listen()
```

ניקוד: 8 נק׳ על `screen = turtle.Screen()`, 12 נק׳ על `screen.onkeypress(...)` לשני המקשים (לא `onkey` — השאלה מבקשת במפורש את שם הבחינה), 5 נק׳ על `screen.listen()` (ולא `turtle.listen()`). טעות נפוצה: משאירים `turtle.onkey`/`turtle.listen()` בלי לעבור לעצם `screen` — אז הקוד עדיין עובד, אבל לא בסגנון שנדרש.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלה 1 הכי נגישה (אין פרמטרים, אין תנאי). שאלות 2–4 דורשות "חשב לפני שמזיזים" ו-`global` עם תנאי עצירה. שאלה 5 — נקודת המבחן המרכזית של המעבדה הזו — דורשת תרגום לעצם `screen` ולשם `onkeypress`, בדיוק כפי שהבחינה כותבת.
