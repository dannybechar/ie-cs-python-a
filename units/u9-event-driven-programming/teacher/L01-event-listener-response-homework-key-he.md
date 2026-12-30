# מפתח למורה · שיעורי בית: יחידה 9.1 — אירוע, מאזין ותגובה (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L01-event-listener-response-homework-he.docx`](../assessment/L01-event-listener-response-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L01-event-listener-response-notes.md`](L01-event-listener-response-notes.md)) ועל [`Events_Reference.py`](solutions/Events_Reference.py), בתרחישים שונים מהמעבדה ([`L01-event-listener-response-lab-key-he.md`](L01-event-listener-response-lab-key-he.md)). כל שאלה היא פונקציית תגובה חדשה — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — שלום בלחיצה · 25 נק׳

```python
import turtle


def greet_click(x, y):
    print("Hello")


turtle.shape("turtle")
turtle.onclick(greet_click)
turtle.done()
```

ניקוד: 15 נק׳ על החתימה `greet_click(x, y)` עם שני פרמטרים, 10 נק׳ על הדפסת `Hello` בכל לחיצה. טעות נפוצה: `def greet_click():` בלי פרמטרים — `TypeError` בלחיצה הראשונה.

## 2 — המיקום של הלחיצה · 30 נק׳

```python
import turtle


def report_position(x, y):
    print("Position", x, y)


turtle.shape("turtle")
turtle.onclick(report_position)
turtle.done()
```

ניקוד: 15 נק׳ על החתימה הנכונה, 15 נק׳ על הדפסת `Position` יחד עם `x` ו-`y`. טעות נפוצה: היפוך הסדר בין `x` ל-`y`, או הדפסת אחד מהם בלבד.

## 3 — סופרים ביקורים (אתגר) · 35 נק׳

```python
import turtle

visits = 0


def count_visits(x, y):
    global visits
    visits = visits + 1
    print("Visit number:", visits)


turtle.shape("turtle")
turtle.onclick(count_visits)
turtle.done()
```

ניקוד: 5 נק׳ על `visits = 0` מחוץ לפונקציה, 15 נק׳ על `global visits` בתוך הפונקציה, 10 נק׳ על `visits = visits + 1`, 5 נק׳ על הדפסת `Visit number:` עם הערך הנוכחי. עם לחיצה ראשונה ושנייה: `Visit number: 1` ואז `Visit number: 2`. טעות נפוצה: שכחת `global` — המונה נשאר 1 בכל לחיצה.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלות 1–2 הכי נגישות. שאלה 3 דורשת `global` (יחידה 8.4), בדיוק כמו שאלת האתגר במעבדה — חזרה מכוונת על אותה נקודת מבחן, בתרחיש שונה.
