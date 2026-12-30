# מפתח למורה · שיעורי בית: יחידה 8.4 — מי מכיר את המשתנה? טווח הכרה ו-global (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-who-knows-this-variable-homework-he.docx`](../assessment/L04-who-knows-this-variable-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L04-who-knows-this-variable-notes.md`](L04-who-knows-this-variable-notes.md)) ועל [`Scope_Reference.py`](solutions/Scope_Reference.py), בתרחישים שונים מהמעבדה ([`L04-who-knows-this-variable-lab-key-he.md`](L04-who-knows-this-variable-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** `nonlocal` אינו נלמד, ואין כאן `return` (קליל רק על דף/בעל-פה, לא בתרגיל מעשי). שאלה 2 ושאלה 3 משלבות פרמטר (8.3) יחד עם `global` (8.4), לא רק בודקות `global` בבידוד.

## 1 — סופרים לחיצות · 25 נק׳

```python
clicks = 0


def count_click():
    global clicks
    clicks = clicks + 1


count_click()
count_click()
count_click()
count_click()
count_click()
print(clicks)
```

ניקוד: 15 נק׳ על `global clicks` בתוך הפונקציה והוספת 1 נכונה, 10 נק׳ על חמישה זימונים והדפסה נכונה → 5. טעות נפוצה: שכחת `global` — אז `clicks = clicks + 1` זורקת `UnboundLocalError`.

## 2 — דלק (פרמטר + global) · 30 נק׳

```python
fuel = 0


def add_fuel(amount):
    global fuel
    fuel = fuel + amount


add_fuel(10)
add_fuel(15)
print(fuel)
```

ניקוד: 5 נק׳ על `fuel = 0` לפני הפונקציה, 15 נק׳ על פונקציה עם פרמטר `amount` ו-`global fuel` שצוברת נכון, 10 נק׳ על שני הזימונים וההדפסה → 25. טעות נפוצה: שכחת `global` (`UnboundLocalError`), או `fuel = amount` במקום `fuel = fuel + amount` (מאפס בכל קריאה במקום לצבור).

## 3 — קופה עם מונה פעולות (פרמטר + שני משתני global) · 35 נק׳

```python
register_total = 0
actions = 0


def add_sale(amount):
    global register_total, actions
    register_total = register_total + amount
    actions = actions + 1


add_sale(20)
add_sale(35)
add_sale(10)
print(register_total)
print(actions)
```

ניקוד: 5 נק׳ על `register_total = 0` ו-`actions = 0` לפני הפונקציה, 15 נק׳ על `global register_total, actions` (או שתי שורות `global` נפרדות — שתי הצורות תקינות) ועדכון נכון של שני המשתנים, 15 נק׳ על שלושת הזימונים ושתי ההדפסות → 65 ו-3. טעות נפוצה: הצהרת `global` לאחד המשתנים בלבד, כך שהשני זורק `UnboundLocalError`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה (`global` בבידוד, בלי פרמטר). שאלות 2–3 הן המשך נקודת הביקורת: שילוב פרמטר עם `global`, ובשאלה 3 — שני משתני `global` באותה פונקציה.
