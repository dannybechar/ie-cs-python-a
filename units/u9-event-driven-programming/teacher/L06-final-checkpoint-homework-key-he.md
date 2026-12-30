# מפתח למורה · שיעורי בית: יחידה 9.6 — משחק הסיכום: מקשים, לחיצה וטיימר (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L06-final-checkpoint-homework-he.docx`](../assessment/L06-final-checkpoint-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L06-final-checkpoint-notes.md`](L06-final-checkpoint-notes.md)) ועל [`Game_Reference.py`](solutions/Game_Reference.py), בתרחישים שונים מהמעבדה ([`L06-final-checkpoint-lab-key-he.md`](L06-final-checkpoint-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — לחיצה מציירת, טיימר סוגר · 30 נק׳

```python
dots = 0
time_left = 8
running = True


def add_dot(x, y):
    global dots
    if running:
        turtle.penup()
        turtle.goto(x, y)
        turtle.dot(10, "blue")
        dots = dots + 1


def tick():
    global time_left, running
    if time_left > 0:
        time_left = time_left - 1
        turtle.ontimer(tick, 1000)
    else:
        running = False
        print(dots)


turtle.onscreenclick(add_dot)
turtle.ontimer(tick, 1000)
turtle.done()
```

ניקוד: 10 נק׳ על ציור הנקודה הכחולה במקום הלחיצה ועל עדכון `dots`, 10 נק׳ על בדיקת `running` בתוך `add_dot` לפני שהיא מוסיפה נקודה (לחיצה אחרי הסוף לא נספרת), 10 נק׳ על `tick()` שסופרת 8 שניות ובסופן מדפיסה את `dots` פעם אחת — כולל הקריאה הראשונה שלה דרך `ontimer(tick, 1000)`, לא קריאה מיידית (אחרת 8 השניות נגמרות בפועל אחרי 7). טעות נפוצה: עדכון `dots` בלי לבדוק `running` קודם — לחיצות אחרי שהזמן נגמר עדיין מעלות את המונה; וגם קריאה מיידית ל-`tick()` במקום תזמון הקריאה הראשונה שלה.

## 2 — בונוס במקלדת, דוח בטיימר · 30 נק׳

```python
bonus = 0
ticks_done = 0


def add_bonus():
    global bonus
    bonus = bonus + 5


def report():
    global bonus, ticks_done
    print(bonus)
    bonus = 0
    ticks_done = ticks_done + 1
    if ticks_done < 4:
        turtle.ontimer(report, 3000)
    else:
        print("Done")


turtle.listen()
turtle.onkey(add_bonus, "b")
turtle.ontimer(report, 3000)
turtle.done()
```

ניקוד: 10 נק׳ על מקש `b` שמוסיף 5 ל-`bonus`, 10 נק׳ על `report()` שמדפיסה את `bonus` הנוכחי ומאפסת אותו חזרה ל-0 בכל קריאה, 10 נק׳ על עצירה אחרי 4 קריאות (`ticks_done`) עם הדפסת `"Done"` במקום לתזמן קריאה חמישית — כולל הקריאה הראשונה דרך `ontimer(report, 3000)`, לא קריאה מיידית (אחרת ארבע ההדפסות וה-`Done` קורים אחרי 9 שניות בפועל, לא 12). טעות נפוצה: לשכוח לאפס את `bonus` אחרי ההדפסה — הערך אז מצטבר לאורך כל הזמן במקום לדווח רק על מה שנוסף בפרק הזמן האחרון; וגם קריאה מיידית ל-`report()` במקום תזמון הקריאה הראשונה שלה.

## 3 — מקלדת וטיימר יחד, בלי לחיצה · 30 נק׳

```python
position = 0
time_left = 10
running = True


def move_left():
    global position
    if running:
        position = position - 1
        print(position)


def move_right():
    global position
    if running:
        position = position + 1
        print(position)


def tick():
    global time_left, running
    if time_left > 0:
        time_left = time_left - 1
        turtle.ontimer(tick, 1000)
    else:
        running = False
        print(position)


turtle.listen()
turtle.onkey(move_left, "Left")
turtle.onkey(move_right, "Right")
turtle.ontimer(tick, 1000)
turtle.done()
```

ניקוד: 10 נק׳ על שתי פונקציות המקשים שמעדכנות ומדפיסות `position`, 10 נק׳ על בדיקת `running` בתוך **שתי** הפונקציות לפני השינוי, 10 נק׳ על `tick()` שסופרת 10 שניות ובסופן משנה `running` ל-`False` ומדפיסה את `position` הסופי — כולל הקריאה הראשונה שלה דרך `ontimer(tick, 1000)`, לא קריאה מיידית (אחרת עשר השניות נגמרות בפועל אחרי 9). טעות נפוצה: בדיקת `running` רק בתוך `tick()` ולא בתוך פונקציות המקשים — המקשים ממשיכים לשנות את `position` גם אחרי שעשר השניות נגמרו; וגם קריאה מיידית ל-`tick()` במקום תזמון הקריאה הראשונה שלה.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 (לחיצה + טיימר) ושאלה 3 (מקלדת + טיימר) דומות במבנה; שאלה 2 שונה — משלבת מקלדת וטיימר דרך דיווח תקופתי במקום דגל עצירה. בכל שלוש השאלות הטעות המרכזית זהה: לבדוק את תנאי הסיום רק במקום אחד במקום בכל פונקציה שמשנה את המצב המשותף.
