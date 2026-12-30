# מפתח למורה · מעבדה: יחידה 9.3 — לוחצים על המפה: לחיצה על המסך וקואורדינטות (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-click-the-map-lab-he.docx`](../assessment/L03-click-the-map-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L03-click-the-map-notes.md`](L03-click-the-map-notes.md)) ועל [`ScreenClick_Reference.py`](solutions/ScreenClick_Reference.py), בתרחישים חדשים ושונים מהמשימות בתוך מפגש הכיתה. כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** פונקציות מותרות (יחידה 9 אחרי יחידה 8); `while`, לולאות מקוננות ומספרים אקראיים אינם נלמדים עדיין.

## 1 — חימום: מה מתקבל בלחיצה · 15 נק׳

```python
def show_point(x, y):
    print("Clicked:", x, y)


turtle.onscreenclick(show_point)
```

ניקוד: 8 נק׳ על החיבור `turtle.onscreenclick(show_point)` עם פונקציה שמקבלת `(x, y)`, 7 נק׳ על הדפסה שכוללת גם את `x` וגם את `y`. טעות נפוצה: פונקציה בלי פרמטרים (כמו בחימום של השיעור עצמו) — אז מתקבלת שגיאה בלחיצה.

## 2 — קפיצה בלי קו · 20 נק׳

```python
def jump_to(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()


turtle.onscreenclick(jump_to)
```

ניקוד: 10 נק׳ על `turtle.penup()` לפני `goto`, 10 נק׳ על `turtle.pendown()` אחרי. טעות נפוצה: מרימים את העט אחרי ה-`goto` במקום לפניו — אז הקו הראשון עדיין מצויר.

## 3 — צבע לפי רביע · 20 נק׳

```python
def mark(x, y):
    turtle.penup()
    if x >= 0 and y >= 0:
        turtle.color("red")
    elif x >= 0 and y < 0:
        turtle.color("blue")
    elif x < 0 and y >= 0:
        turtle.color("green")
    else:
        turtle.color("yellow")
    turtle.goto(x, y)
    turtle.stamp()


turtle.onscreenclick(mark)
```

ניקוד: 12 נק׳ על שרשרת `if`/`elif`/`else` נכונה עם `and` (ארבעה מסלולים, לא ארבעה `if` נפרדים), 8 נק׳ על חותמת בפועל (`stamp`) בצבע הנכון. טעות נפוצה: החלפה בין הרביעים (למשל בדיקת `y` לפני `x`) — נותנת צבעים הפוכים בלחיצות על הצירים.

## 4 — ספירה לאחור בלחיצות · 20 נק׳

```python
counter = 3


def countdown(x, y):
    global counter
    if counter > 0:
        counter = counter - 1
        print(counter)
    else:
        print("Done")


turtle.onscreenclick(countdown)
```

ניקוד: 8 נק׳ על `global counter` ומשתנה שמתחיל ב-3 מחוץ לפונקציה, 8 נק׳ על ההקטנה וההדפסה כשהערך גדול מ-0, 4 נק׳ על `Done` כשהגיע ל-0 בלי להקטין עוד (לא שלילי). טעות נפוצה: בלי `global` — השורה `counter = counter - 1` זורקת שגיאה, או שהמשתנה מתאפס בכל לחיצה.

## 5 — כפתור שמאלי וכפתור ימני (אתגר) · 25 נק׳

```python
def left_click(x, y):
    print("Left")


def right_click(x, y):
    print("Right")


turtle.onclick(left_click, btn=1)
turtle.onscreenclick(right_click, btn=3)
```

ניקוד: 10 נק׳ על `turtle.onclick(left_click, btn=1)`, 10 נק׳ על `turtle.onscreenclick(right_click, btn=3)`, 5 נק׳ על כך ששתי הפונקציות אכן מקבלות `(x, y)`. טעות נפוצה: רישום שתי הפונקציות על אותו `onscreenclick` (בלי `btn=`) — אז כל לחיצה, בכל כפתור, מפעילה את שתיהן.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–2 הכי נגישות (חיבור בודד, בלי תנאי). שאלה 3 דורשת שרשרת `and`/`elif` מדויקת. שאלה 4 דורשת `global` עם תנאי עצירה. שאלה 5 — נקודת המבחן המרכזית של המעבדה הזו — דורשת הבחנה בין `turtle.onclick` (הצב) ל-`turtle.onscreenclick` (המסך) ובין שני הכפתורים.
