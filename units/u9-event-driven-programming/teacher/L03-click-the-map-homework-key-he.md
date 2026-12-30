# מפתח למורה · שיעורי בית: יחידה 9.3 — לוחצים על המפה: לחיצה על המסך וקואורדינטות (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-click-the-map-homework-he.docx`](../assessment/L03-click-the-map-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L03-click-the-map-notes.md`](L03-click-the-map-notes.md)) ועל [`ScreenClick_Reference.py`](solutions/ScreenClick_Reference.py), בתרחישים שונים מהמעבדה ([`L03-click-the-map-lab-key-he.md`](L03-click-the-map-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** `while`, לולאות מקוננות ומספרים אקראיים אינם נלמדים עדיין.

## 1 — צד ימין או שמאל · 25 נק׳

```python
def side(x, y):
    if x >= 0:
        print("Right side")
    else:
        print("Left side")


turtle.onscreenclick(side)
```

ניקוד: 15 נק׳ על `if`/`else` לפי הסימן של `x` (לא `y`), 10 נק׳ על החיבור ל-`turtle.onscreenclick`. טעות נפוצה: בדיקה לפי `y` במקום `x`, או `>` במקום `>=` (הנקודה x=0 צריכה "Right side").

## 2 — שם לרביע · 30 נק׳

```python
def zone(x, y):
    if x >= 0 and y >= 0:
        print("Top-Right")
    elif x >= 0 and y < 0:
        print("Bottom-Right")
    elif x < 0 and y >= 0:
        print("Top-Left")
    else:
        print("Bottom-Left")


turtle.onscreenclick(zone)
```

ניקוד: 20 נק׳ על שרשרת `if`/`elif`/`else` עם `and` שמכסה את ארבעת הרביעים נכון, 10 נק׳ על הדפסה בלבד (בלי `stamp` — השאלה לא דורשת ציור). טעות נפוצה: החלפת השמות בין "Top" ל-"Bottom" (בלבול בין סימן `y` חיובי לשלילי).

## 3 — ציור עד ארבע לחיצות (אתגר) · 35 נק׳

```python
clicks = 0


def trace(x, y):
    global clicks
    if clicks < 4:
        turtle.goto(x, y)
        clicks = clicks + 1
    else:
        print("Finished")


turtle.onscreenclick(trace)
```

ניקוד: 10 נק׳ על `global clicks` ומונה שמתחיל ב-0 מחוץ לפונקציה, 15 נק׳ על `turtle.goto(x, y)` עם העט למטה (בברירת המחדל) בארבע הלחיצות הראשונות בלבד, 10 נק׳ על `Finished` מהלחיצה החמישית ואילך בלי תזוזה נוספת. טעות נפוצה: בדיקת `clicks <= 4` (מצייר חמישה קטעים במקום שלושה), או שכחת `global` כך שהמונה לא מתקדם.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה (תנאי יחיד). שאלה 2 דורשת שרשרת `and`/`elif` מדויקת לארבעת הרביעים. שאלה 3 משלבת `global` עם תנאי עצירה ועם `goto` שמצייר קו — נקודת המבחן המרכזית של שיעורי הבית האלה.
