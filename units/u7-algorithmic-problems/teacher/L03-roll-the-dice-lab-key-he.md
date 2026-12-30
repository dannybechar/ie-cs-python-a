# מפתח למורה · מעבדה: יחידה 7.3 — מספרים אקראיים וסימולציה (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-roll-the-dice-lab-he.docx`](../assessment/L03-roll-the-dice-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L03-roll-the-dice-notes.md`](L03-roll-the-dice-notes.md)) ועל [`Random_Reference.py`](solutions/Random_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** כל שאלות המעבדה משתמשות ב-`random.randint` בלבד (כמו במשימות המאושרות של השיעור); `randrange` ו-`random.random()` נבחנים כזיהוי בלבד (ראו שקופיות ובדיקת היציאה), לא בכתיבת קוד.

## 1 — הטלת קובייה מוגברת · 15 נק׳

```python
roll = random.randint(1, 20)
print(roll)
if roll == 20:
    print("Critical hit")
```

ניקוד: 8 נק׳ על `random.randint(1, 20)` ושמירה במשתנה לפני ההדפסה (לא לקרוא ל-`randint` פעמיים — פעם להדפיס ופעם לבדוק), 7 נק׳ על התנאי `if roll == 20` עם ההדפסה הנכונה. טעות נפוצה: קריאה חוזרת ל-`random.randint(1, 20)` בתוך התנאי — אז הערך שנבדק אינו הערך שהודפס.

## 2 — הטלות אי-זוגיות · 20 נק׳

```python
def odd_rolls():
    count = 0
    total = 0
    for i in range(25):
        roll = random.randint(1, 6)
        total = total + roll
        if roll % 2 == 1:
            count = count + 1
    print(count)
    print(total)
```

ניקוד: 5 נק׳ על `def odd_rolls():`, 5 נק׳ על `random.randint(1, 6)` בתוך לולאה של 25 סבבים, 5 נק׳ על המונה (`count`, מתעדכן כש-`roll % 2 == 1`), 5 נק׳ על הצובר (`total`). טעות נפוצה: בדיקת אי-זוגיות הפוכה (`roll % 2 == 0`), או צבירת `total` רק כש-`roll` אי-זוגי במקום בכל סבב.

## 3 — ניחוש עד 50 · 20 נק׳

```python
def number_game():
    secret = random.randint(1, 50)
    attempts = 1
    guess = int(input("Guess 1-50: "))
    while guess != secret:
        if guess < secret:
            print("Too low")
        else:
            print("Too high")
        guess = int(input("Guess 1-50: "))
        attempts = attempts + 1
    print(attempts)
```

ניקוד: 5 נק׳ על `secret = random.randint(1, 50)` **פעם אחת, לפני** הלולאה, 10 נק׳ על `while guess != secret` עם `Too low` / `Too high` נכונים, 5 נק׳ על מונה הניסיונות ומדפסתו בסוף. טעות נפוצה: הגרלת `secret` מחדש בתוך הלולאה (המספר הסודי משתנה תוך כדי המשחק).

## 4 — הליכה אקראית שנייה (Turtle) · 25 נק׳

```python
def random_path():
    long_steps = 0
    distance = 0
    for i in range(15):
        turtle.right(random.randint(0, 360))
        step = random.randint(20, 50)
        turtle.forward(step)
        distance = distance + step
        if step > 35:
            long_steps = long_steps + 1
    print(long_steps)
    print(distance)
```

ניקוד: 5 נק׳ על `def random_path():` עם לולאת 15 סבבים, 5 נק׳ על `turtle.right(random.randint(0, 360))`, 5 נק׳ על שמירת הצעד במשתנה לפני התקדמות (`step = random.randint(20, 50)`, ואז `turtle.forward(step)` — לא לקרוא ל-`randint` פעמיים), 5 נק׳ על המונה (`long_steps`, כש-`step > 35`), 5 נק׳ על הצובר (`distance`). טעות נפוצה: קריאה נפרדת ל-`random.randint(20, 50)` בתוך `turtle.forward(...)` ובנפרד כש-בודקים `> 35` — אז הצעד שמצויר שונה מהצעד שנספר.

## 5 — זוג קוביות — כמה פעמים double · 20 נק׳

```python
def dice_pair():
    doubles = 0
    for i in range(10):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        if dice1 == dice2:
            doubles = doubles + 1
    print(doubles)
```

ניקוד: 5 נק׳ על `def dice_pair():` עם לולאה של 10 סבבים, 5 נק׳ על שתי קריאות נפרדות ל-`random.randint(1, 6)` (אחת לכל קובייה, בכל סבב), 5 נק׳ על התנאי `dice1 == dice2`, 5 נק׳ על המונה `doubles` והדפסתו בסוף (לא בכל סבב). טעות נפוצה: קריאה אחת בלבד ל-`randint` ושימוש באותו ערך לשתי הקוביות — אז תמיד יוצא `double`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלה 1 הכי נגישה (קריאה בודדת ל-`randint` ותנאי). שאלות 2 ו-5 דורשות הבחנה בין שמירת ערך אקראי במשתנה (וקריאה אליו כמה פעמים) לבין קריאה חוזרת ל-`randint` שמגרילה שוב. שאלות 3–4 הן ההרחבה של משימות הכיתה (`guess_game`, `random_walk`) לטווחים אחרים — נקודת המבחן המרכזית: מתי מגרילים (פעם אחת, לפני) ומתי בודקים.
