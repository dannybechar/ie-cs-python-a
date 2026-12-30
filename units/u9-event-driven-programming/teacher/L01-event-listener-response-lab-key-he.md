# מפתח למורה · מעבדה: יחידה 9.1 — אירוע, מאזין ותגובה (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L01-event-listener-response-lab-he.docx`](../assessment/L01-event-listener-response-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L01-event-listener-response-notes.md`](L01-event-listener-response-notes.md)) ועל [`Events_Reference.py`](solutions/Events_Reference.py). כל שאלה היא פונקציית תגובה חדשה שהתלמיד כותב ובודק על ידי לחיצה על הצב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** הפגישה הזאת (30 במאי 2027) מאוחדת עם 9.2 ומצומצמת לפתיחה קצרה; המעבדה לכן מודרכת ופשוטה יותר מהרגיל — ראו `course-map.md` לטבלת המיפוי שלאחר הבחינה. `turtle.onscreenclick`, מקלדת וטיימר אינם נלמדים עדיין ואינם מופיעים כאן.

## 1 — לחיצה ראשונה · 15 נק׳

```python
import turtle


def say_click(x, y):
    print("Click!")


turtle.shape("turtle")
turtle.onclick(say_click)
turtle.done()
```

ניקוד: 8 נק׳ על החתימה `say_click(x, y)` עם שני פרמטרים (גם אם אינם בשימוש), 7 נק׳ על `turtle.onclick(say_click)` עם שם הפונקציה בלבד, בלי סוגריים. טעות נפוצה: `turtle.onclick(say_click())` — מריץ את הפונקציה מיד, גורם ל-`TypeError` בטרם מתבצעת לחיצה כלשהי.

## 2 — איפה לחצו? · 20 נק׳

```python
import turtle


def report_click(x, y):
    print("Clicked", x, y)


turtle.shape("turtle")
turtle.onclick(report_click)
turtle.done()
```

ניקוד: 10 נק׳ על החתימה `report_click(x, y)`, 10 נק׳ על הדפסת `Clicked` יחד עם שני הפרמטרים. טעות נפוצה: הדפסת `x` בלבד, או שכחת המילה `Clicked`.

## 3 — לחיצה מזיזה · 20 נק׳

```python
import turtle


def turn_and_move(x, y):
    turtle.right(90)
    turtle.forward(50)


turtle.shape("turtle")
turtle.onclick(turn_and_move)
turtle.done()
```

ניקוד: 10 נק׳ על `turtle.right(90)` לפני התקדמות, 10 נק׳ על `turtle.forward(50)`. אחרי ארבע לחיצות (4×90°=360°) הצב חוזר לכיוון ולמקום ההתחלתיים. טעות נפוצה: סדר הפוך (`forward` לפני `right`) — עדיין "עובד" אבל לא חוזר לאותה נקודת מוצא לאחר אותו מספר לחיצות אם הסדר התחלף בלי עקביות; מקובל כל עוד הסדר קבוע.

## 4 — שתי הדפסות בתגובה אחת · 20 נק׳

```python
import turtle


def greet_twice(x, y):
    print("Hello")
    print("Welcome")


turtle.shape("turtle")
turtle.onclick(greet_twice)
turtle.done()
```

ניקוד: 10 נק׳ על הדפסת `Hello`, 10 נק׳ על הדפסת `Welcome` מיד אחריה, באותה קריאה לפונקציה. טעות נפוצה: הדפסת שתי המילים בשורה אחת (`print("Hello", "Welcome")`) במקום שתי שורות נפרדות.

## 5 — סופרים לחיצות (אתגר) · 25 נק׳

```python
import turtle

clicks = 0


def count_click(x, y):
    global clicks
    clicks = clicks + 1
    print("Clicks:", clicks)


turtle.shape("turtle")
turtle.onclick(count_click)
turtle.done()
```

ניקוד: 5 נק׳ על `clicks = 0` מחוץ לפונקציה, 10 נק׳ על `global clicks` בתוך הפונקציה, 5 נק׳ על `clicks = clicks + 1`, 5 נק׳ על הדפסת `Clicks:` עם הערך הנוכחי. טעות נפוצה: שכחת `global` — המונה "מתאפס" לכל קריאה ולעולם לא עולה מעל 1, או `UnboundLocalError`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~60, ממוצע ~80, מצטיין ~98. שאלות 1–2 הכי נגישות (פונקציית תגובה בודדת, בלי מצב). שאלה 5 היא היחידה שדורשת `global` (יחידה 8.4) — נקודת המבחן המרכזית של המעבדה הזו, ומכוונת ישירות למה שיבוא ביחידה 9.2.
