# מפתח למורה · מעבדה: יחידה 9.5 — הצב זז לבד: אנימציה עם טיימר (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L05-turtle-moves-by-itself-lab-he.docx`](../assessment/L05-turtle-moves-by-itself-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L05-turtle-moves-by-itself-notes.md`](L05-turtle-moves-by-itself-notes.md)) ועל [`Timer_Reference.py`](solutions/Timer_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב (אותו קובץ `.py` לכל השאלות, הרצה אחת בכל פעם) — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** אירועי מקלדת ולחיצה (9.1–9.4) אינם נדרשים כאן — המעבדה הזאת עוסקת רק בטיימר.

## 1 — שרשרת טיימר בודדת · 15 נק׳

```python
def tick_print():
    print("tick")
    turtle.ontimer(tick_print, 500)


tick_print()
turtle.done()
```

ניקוד: 8 נק׳ על `turtle.ontimer(tick_print, 500)` — שם הפונקציה בלי סוגריים (לא `tick_print()`, אותה טעות בדיוק כמו בחימום של השיעור והתוצאה שלה: `RecursionError`), 7 נק׳ על קריאה ראשונה אחת בלבד ל-`tick_print()` שמתחילה את השרשרת. טעות נפוצה: כתיבת `ontimer(tick_print(), 500)`.

## 2 — מרחק לעומת תדירות · 15 נק׳

```python
def step_right():
    turtle.forward(10)
    turtle.ontimer(step_right, 50)


step_right()
turtle.done()
```

ניקוד: 8 נק׳ על `turtle.forward(10)` בתוך הפונקציה, 7 נק׳ על `turtle.ontimer(step_right, 50)` שמתזמן שוב לתמיד, בלי תנאי עצירה. טעות נפוצה: לשכוח את הקריאה הראשונה `step_right()` מחוץ לפונקציה — בלעדיה השרשרת לא מתחילה כלל.

## 3 — קפיצה אנכית מהקצוות · 20 נק׳

```python
dy = 5


def bounce_vertical():
    global dy
    turtle.sety(turtle.ycor() + dy)
    if turtle.ycor() > 150 or turtle.ycor() < -150:
        dy = -dy
    turtle.ontimer(bounce_vertical, 30)


bounce_vertical()
turtle.done()
```

ניקוד: 10 נק׳ על `global dy` ועדכון `dy = -dy` בשני הגבולות הנכונים (150 ו--150), 10 נק׳ על `turtle.sety(turtle.ycor() + dy)` יחד עם `turtle.ontimer(bounce_vertical, 30)` לתמיד. טעות נפוצה: בדיקת הגבול *לפני* התזוזה במקום אחריה (כמו הדוגמה האופקית בשיעור, עם `dx`).

## 4 — עצירה והפעלה מחדש · 25 נק׳

```python
dx = 5
running = True


def move():
    if running:
        turtle.setx(turtle.xcor() + dx)
    turtle.ontimer(move, 30)


def stop_motion():
    global running
    running = False


def start_motion():
    global running
    running = True


turtle.listen()
turtle.onkey(stop_motion, "space")
turtle.onkey(start_motion, "r")
move()
turtle.done()
```

ניקוד: 10 נק׳ על `move()` שמזיזה רק אם `running`, אבל **מתזמנת את עצמה מחדש תמיד** (בלי תנאי) — כך יש שרשרת טיימר **אחת ויחידה** לכל אורך הריצה, 10 נק׳ על `stop_motion`/`start_motion` שרק מחליפות את `running` (בלי להתחיל שרשרת חדשה), 5 נק׳ על חיבור נכון: `space` ל-`stop_motion`, `r` ל-`start_motion`, יחד עם `turtle.listen()`. **למה לא הגרסה הקודמת:** פתרון שבו `start_motion` קוראת שוב ל-`move()` ומתחילה שרשרת חדשה נכשל בלחיצות עצירה/הפעלה מהירות — שרשרת ישנה שכבר תוזמנה לפני העצירה עדיין ממתינה, ומתעוררת *אחרי* ש-`start_motion` כבר התחילה שרשרת חדשה; שתי השרשראות ממשיכות במקביל והצב זז כפול מהר. הגרסה כאן נמנעת מכך לגמרי כי שרשרת הטיימר אף פעם לא נעצרת ולא מתחילה מחדש — רק הדגל `running` קובע אם יש תזוזה בכל סימון. טעות נפוצה: לבדוק `running` לפני שמתזמנים מחדש (כמו בגרסה הקודמת) — זה מה שפותח את הסיכון לשתי שרשראות.

## 5 — מהירות לפי קלט · 25 נק׳

```python
distance = int(input("distance: "))
wait_ms = int(input("wait_ms: "))


def move_by_input():
    turtle.forward(distance)
    turtle.ontimer(move_by_input, wait_ms)


move_by_input()
turtle.done()
```

ניקוד: 10 נק׳ על קליטת `distance` ו-`wait_ms` מהמשתמש (עם `int(input(...))`), 10 נק׳ על שימוש נכון בשני המשתנים בתוך `move_by_input` — `turtle.forward(distance)` ו-`turtle.ontimer(move_by_input, wait_ms)`, 5 נק׳ על קריאה ראשונה אחת שמתחילה את השרשרת. טעות נפוצה: החלפה בין שני הארגומנטים — שימוש ב-`wait_ms` בתוך `forward` ו/או ב-`distance` בתוך `ontimer`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–2 הכי נגישות (שרשרת טיימר בודדת, בלי מצב משותף). שאלות 3–4 דורשות ניהול `global` ודגל מצב (`running`) לצד הגבול הנכון לבדיקה. שאלה 5 דורשת להחיל את אותה שרשרת עם פרמטרים שמגיעים מהמשתמש ולא קבועים בקוד — נקודת המבחן המרכזית של המעבדה הזו.
