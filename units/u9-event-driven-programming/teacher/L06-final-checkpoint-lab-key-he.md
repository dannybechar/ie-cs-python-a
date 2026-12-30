# מפתח למורה · מעבדה: יחידה 9.6 — משחק הסיכום: מקשים, לחיצה וטיימר (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L06-final-checkpoint-lab-he.docx`](../assessment/L06-final-checkpoint-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L06-final-checkpoint-notes.md`](L06-final-checkpoint-notes.md)) ועל [`Game_Reference.py`](solutions/Game_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב (אותו קובץ `.py` לכל השאלות, הרצה אחת בכל פעם) — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** זוהי המעבדה המסכמת של כל היחידה: שאלות 1–3 מתרגלות כל אירוע לבדו, ושאלות 4–5 משלבות אותם — שאלה 5 היא משימת השילוב העשירה ביותר בכל ערכת החומרים.

## 1 — תזוזה וניקוד במקלדת · 15 נק׳

```python
score = 0


def move_up():
    global score
    turtle.sety(turtle.ycor() + 15)
    score = score + 1
    print(score)


def move_down():
    global score
    turtle.sety(turtle.ycor() - 15)
    score = score + 1
    print(score)


turtle.listen()
turtle.onkey(move_up, "Up")
turtle.onkey(move_down, "Down")
turtle.done()
```

ניקוד: 8 נק׳ על כיוון נכון לכל מקש (`+15`/`-15`), 7 נק׳ על `global score` עם עדכון והדפסה אחרי כל תזוזה. טעות נפוצה: לשכוח `global score` בתוך הפונקציות — גורם ל-`UnboundLocalError` על `score = score + 1`.

## 2 — לחיצה מזיזה מטרה · 15 נק׳

```python
target_x = 0
target_y = 0
clicks = 0


def place_target(x, y):
    global target_x, target_y, clicks
    target_x = x
    target_y = y
    clicks = clicks + 1
    print(target_x, target_y, clicks)


turtle.onscreenclick(place_target)
turtle.done()
```

ניקוד: 8 נק׳ על `place_target(x, y)` עם שני הפרמטרים ששמורים ל-`target_x`/`target_y`, 7 נק׳ על מונה `clicks` ועל חיבור נכון: `turtle.onscreenclick(place_target)` — שם הפונקציה בלי סוגריים. טעות נפוצה: `turtle.onscreenclick(place_target())` — אותה משפחת טעות שתועדה כבר בחימומים של 9.1, 9.4 ו-9.5.

## 3 — טיימר עצמאי · 20 נק׳

```python
seconds_left = 10


def countdown():
    global seconds_left
    if seconds_left > 0:
        seconds_left = seconds_left - 1
        print(seconds_left)
        turtle.ontimer(countdown, 1000)
    else:
        print("Time's up")


countdown()
turtle.done()
```

ניקוד: 10 נק׳ על מבנה ה-`if`/`else` ששומר שהשרשרת ממשיכה רק כל עוד `seconds_left > 0`, 10 נק׳ על סדר נכון (קודם מורידים ואז מדפיסים) ועל `"Time's up"` שמודפס פעם אחת בלבד. טעות נפוצה: בלי ה-`else`, התוכנית מדפיסה `"Time's up"` שוב ושוב במקום פעם אחת, כי שום דבר לא עוצר את הקריאות.

## 4 — חוסמים תנועה אחרי הזמן · 25 נק׳

```python
time_left = 20


def tick():
    global time_left
    if time_left > 0:
        time_left = time_left - 1
        turtle.ontimer(tick, 1000)


def move_left():
    if time_left > 0:
        turtle.setx(turtle.xcor() - 10)
    else:
        print("moves blocked")


def move_right():
    if time_left > 0:
        turtle.setx(turtle.xcor() + 10)
    else:
        print("moves blocked")


turtle.listen()
turtle.onkey(move_left, "Left")
turtle.onkey(move_right, "Right")
tick()
turtle.done()
```

ניקוד: 10 נק׳ על `tick()` שסופר לאחור באופן עצמאי, 15 נק׳ על שתי פונקציות התזוזה שבודקות `time_left > 0` **בכל קריאה שלהן** לפני שהן זזות, ומדפיסות `"moves blocked"` אחרת. טעות נפוצה: בדיקת `time_left` רק פעם אחת, בתחילת התוכנית, במקום בתוך כל פונקציית תזוזה בכל פעם שהיא נקראת.

## 5 — המשחק המלא: מקשים, לחיצה וטיימר יחד · 25 נק׳

```python
score = 0
target_x = 150
target_y = 100
time_left = 15
running = True


def check_hit():
    global score
    if turtle.distance(target_x, target_y) < 20:
        score = score + 1
        print(score)


def move_left():
    if running:
        turtle.setx(turtle.xcor() - 10)
        check_hit()


def move_right():
    if running:
        turtle.setx(turtle.xcor() + 10)
        check_hit()


def place_target(x, y):
    global target_x, target_y
    target_x = x
    target_y = y


def tick():
    global time_left, running
    if time_left > 0:
        time_left = time_left - 1
        turtle.ontimer(tick, 1000)
    else:
        running = False
        print("Final score:", score)


turtle.listen()
turtle.onkey(move_left, "Left")
turtle.onkey(move_right, "Right")
turtle.onscreenclick(place_target)
tick()
turtle.done()
```

ניקוד: 10 נק׳ על שתי פונקציות התזוזה שבודקות `running` וקוראות ל-`check_hit()` אחרי התזוזה, 8 נק׳ על `place_target(x, y)` שמעדכנת `target_x`/`target_y` מלחיצה על המסך, 7 נק׳ על `tick()` שסופרת לאחור ובסופה משנה `running` ל-`False` ומדפיסה את הניקוד הסופי. טעות נפוצה: לשים `running = False` בתוך פונקציות התזוזה במקום בתוך `tick()` — אז המשחק אף פעם לא נגמר מעצמו.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–3 הכי נגישות (כל אירוע לבדו, עם מצב משותף פשוט). שאלה 4 דורשת שילוב של טיימר ומקלדת דרך משתנה משותף שנבדק בכל קריאה. שאלה 5 משלבת את שלושת האירועים ואת כל מנגנוני המצב (פגיעה, הזזת מטרה, סיום) יחד — נקודת המבחן המרכזית של המעבדה הזו, ושל היחידה כולה.
