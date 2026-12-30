# מפתח למורה · שיעורי בית: יחידה 9.4 — נוהגים עם החצים: אירועי מקלדת (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-drive-with-the-arrows-homework-he.docx`](../assessment/L04-drive-with-the-arrows-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L04-drive-with-the-arrows-notes.md`](L04-drive-with-the-arrows-notes.md)) ועל [`Keys_Reference.py`](solutions/Keys_Reference.py), בתרחישים שונים מהמעבדה ([`L04-drive-with-the-arrows-lab-key-he.md`](L04-drive-with-the-arrows-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** `while`, לולאות מקוננות ומספרים אקראיים אינם נלמדים עדיין.

## 1 — צבע לפי מקש · 25 נק׳

```python
def turn_red():
    turtle.color("red")


def turn_blue():
    turtle.color("blue")


turtle.listen()
turtle.onkey(turn_red, "r")
turtle.onkey(turn_blue, "b")
```

ניקוד: 10 נק׳ על שתי הפונקציות בלי פרמטרים, 10 נק׳ על חיבור נכון של כל מקש לצבע שלו (`"r"`, `"b"`), 5 נק׳ על `turtle.listen()`. טעות נפוצה: החלפה בין המקשים, או שכחת `turtle.listen()` — הצב לא מגיב בכלל.

## 2 — גבול אחר · 30 נק׳

```python
def move_right():
    new_x = turtle.xcor() + 15
    if new_x <= 180:
        turtle.setx(new_x)


turtle.onkey(move_right, "Right")
```

ניקוד: 10 נק׳ על חישוב `new_x` לפני התזוזה, 15 נק׳ על תנאי הגבול הנכון (`<= 180`, לא 200), 5 נק׳ על `turtle.setx(new_x)` בתוך ה-`if`. טעות נפוצה: השארת הגבול הישן (200) במקום 180, או תזוזה לפני הבדיקה.

## 3 — משחררים את הרווח (אתגר) · 35 נק׳

```python
releases = 0


def key_count():
    global releases
    releases = releases + 1
    if releases == 3:
        print("Done")


turtle.listen()
turtle.onkeyrelease(key_count, "space")
```

ניקוד: 10 נק׳ על `global releases` ומונה שמתחיל ב-0, 15 נק׳ על `turtle.onkeyrelease` (לא `onkey`/`onkeypress`) לחיבור המקש, 10 נק׳ על `Done` בדיוק בשחרור השלישי. טעות נפוצה: חיבור עם `turtle.onkey` במקום `turtle.onkeyrelease` — הפונקציה אז רצה בלחיצה, לא בשחרור.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה. שאלה 2 דורשת "חשב לפני שמזיזים" עם גבול חדש. שאלה 3 דורשת הבחנה בין `onkey`/`onkeypress` (לחיצה) לבין `onkeyrelease` (שחרור) — נקודת המבחן המרכזית של שיעורי הבית האלה.
