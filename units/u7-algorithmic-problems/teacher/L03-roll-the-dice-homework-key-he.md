# מפתח למורה · שיעורי בית: יחידה 7.3 — מספרים אקראיים וסימולציה (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-roll-the-dice-homework-he.docx`](../assessment/L03-roll-the-dice-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L03-roll-the-dice-notes.md`](L03-roll-the-dice-notes.md)) ועל [`Random_Reference.py`](solutions/Random_Reference.py), בתרחישים שונים מהמעבדה ([`L03-roll-the-dice-lab-key-he.md`](L03-roll-the-dice-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — מזל היום · 25 נק׳

```python
number = random.randint(1, 10)
print(number)
if number == 7:
    print("Lucky day")
```

ניקוד: 15 נק׳ על `random.randint(1, 10)` ושמירה במשתנה לפני ההדפסה, 10 נק׳ על התנאי `if number == 7`. טעות נפוצה: קריאה חוזרת ל-`random.randint(1, 10)` בתוך התנאי במקום בדיקת הערך שנשמר.

## 2 — כמה שישיות · 30 נק׳

```python
def sixes_count():
    count = 0
    for i in range(20):
        roll = random.randint(1, 6)
        if roll == 6:
            count = count + 1
    print(count)
```

ניקוד: 10 נק׳ על `def sixes_count():` עם לולאה של 20 סבבים, 10 נק׳ על `random.randint(1, 6)` בכל סבב, 10 נק׳ על המונה `count` והדפסתו בסוף (לא בכל סבב). טעות נפוצה: `count = 0` בתוך הלולאה — מאפס בכל סבב.

## 3 — ניחוש קטן · 35 נק׳

```python
def guess_small():
    secret = random.randint(1, 10)
    attempts = 1
    guess = int(input("Guess 1-10: "))
    while guess != secret:
        guess = int(input("Guess 1-10: "))
        attempts = attempts + 1
    print(attempts)
```

ניקוד: 10 נק׳ על `secret = random.randint(1, 10)` פעם אחת לפני הלולאה, 15 נק׳ על `while guess != secret` עם קליטת ניחוש חדש בכל סבב (מתקבל גם עם `Too low`/`Too high`, שלא נדרשו כאן), 10 נק׳ על מונה הניסיונות ומדפסתו בסוף. טעות נפוצה: הגרלת `secret` מחדש בתוך הלולאה, או שכחת עדכון `attempts`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה. שאלות 2–3 דורשות הבחנה בין מונה שמתאפס פעם אחת בלבד לבין ערך אקראי שנגרל פעם אחת ולא בכל סבב — אותה נקודת מבחן כמו במעבדה, בתרגול נוסף.
