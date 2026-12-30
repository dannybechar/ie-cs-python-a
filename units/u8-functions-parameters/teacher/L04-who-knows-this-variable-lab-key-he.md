# מפתח למורה · מעבדה: יחידה 8.4 — מי מכיר את המשתנה? טווח הכרה, global ונקודת ביקורת (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-who-knows-this-variable-lab-he.docx`](../assessment/L04-who-knows-this-variable-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L04-who-knows-this-variable-notes.md`](L04-who-knows-this-variable-notes.md)) ועל [`Scope_Reference.py`](solutions/Scope_Reference.py), בתרחישים שונים מהתרגילים שבדף השיעור עצמו (`grow_step`, `draw_square`/`show_line`/`checkpoint`) — אותם מושגים, דוגמאות חדשות. כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** `nonlocal` אינו נלמד. בהתאם לכלל התוכנית (`return` קליל, פעיל רק על דף/בעל-פה, **אף פעם לא בתרגיל מעשי**), אף שאלה כאן אינה דורשת `return` — שאלות 4–5 הן נקודת הביקורת של היחידה ומשלבות פרמטר (8.3) יחד עם `global` (8.4), לא רק בודקות `global` בבידוד.

## 1 — סופרים ביקורים · 15 נק׳

```python
visits = 0


def add_visit():
    global visits
    visits = visits + 1


add_visit()
add_visit()
add_visit()
add_visit()
print(visits)
```

ניקוד: 8 נק׳ על `global visits` בתוך הפונקציה והוספת 1 נכונה, 7 נק׳ על ארבעה זימונים והדפסה נכונה → 4. טעות נפוצה: שכחת `global` — אז `visits = visits + 1` זורקת `UnboundLocalError`.

## 2 — אותו שם, בפנים ובחוץ · 20 נק׳

```python
def local_demo():
    x = 50
    print("Inside:", x)


x = 5
local_demo()
print("Outside:", x)
```

ניקוד: 10 נק׳ על פונקציה עם משתנה מקומי `x = 50` והדפסה נכונה בתוכה, 10 נק׳ על הקוד מחוץ לפונקציה (`x = 5`, הזימון, וההדפסה אחריו) שמראה ש-`x` החיצוני נשאר 5. טעות נפוצה: הוספת `global x` בתוך `local_demo` — זה הופך את השאלה ל"אותו משתנה" ושתי ההדפסות היו יוצאות 50, בניגוד לכוונת התרגיל (הפגנת הצללה מקומית).

## 3 — ריבוע שגדל · 20 נק׳

```python
import turtle

size = 20


def grow_square():
    global size
    for side in range(4):
        turtle.forward(size)
        turtle.left(90)
    size = size + 10


for i in range(4):
    grow_square()
```

ניקוד: 10 נק׳ על `global size` וציור הריבוע הנוכחי נכון, 10 נק׳ על הוספת 10 ל-`size` **בסוף** הפונקציה וארבעה זימונים בלולאה. טעות נפוצה: הוספת 10 ל-`size` **לפני** הציור — אז הריבוע הראשון יוצא בגודל 30 במקום 20; או שכחת `global` (`size = size + 10` תזרוק `UnboundLocalError`).

## 4 — צבירת ניקוד (פרמטר + global) · 25 נק׳

```python
total_score = 0


def add_score(points):
    global total_score
    total_score = total_score + points


add_score(10)
add_score(5)
add_score(20)
print(total_score)
```

ניקוד: 5 נק׳ על `total_score = 0` לפני הפונקציה, 10 נק׳ על פונקציה עם פרמטר `points` ו-`global total_score` שצוברת נכון, 10 נק׳ על שלושת הזימונים וההדפסה הסופית → 35. טעות נפוצה: שכחת `global` (`UnboundLocalError`), או צבירה שגויה (`total_score = points` במקום `total_score = total_score + points`).

## 5 — ריבועים עם מונה (פרמטר + global) · 20 נק׳

```python
import turtle

shapes_drawn = 0


def draw_and_count(size):
    for side in range(4):
        turtle.forward(size)
        turtle.left(90)
    global shapes_drawn
    shapes_drawn = shapes_drawn + 1


draw_and_count(40)
draw_and_count(70)
draw_and_count(100)
print(shapes_drawn)
```

ניקוד: 5 נק׳ על `shapes_drawn = 0` לפני הפונקציה, 8 נק׳ על פונקציה עם פרמטר `size` שמציירת ריבוע ועל `global shapes_drawn`, 7 נק׳ על שלושת הזימונים בגדלים שונים וההדפסה הסופית → 3. טעות נפוצה: שכחת `global` למונה (הציור עצמו לא תלוי ב-`global`, כי `size` כאן הוא פרמטר ולא משתנה חיצוני — רק המונה `shapes_drawn` צריך `global`).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–3 הכי נגישות (`global` בבידוד, בלי פרמטר). שאלות 4–5 הן נקודת הביקורת: שילוב פרמטר (8.3) עם `global` (8.4) באותה פונקציה — נקודת המבחן המרכזית של המעבדה הזו ושל סיום היחידה.
