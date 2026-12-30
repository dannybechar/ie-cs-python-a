# מפתח למורה · שיעורי בית: יחידה 9.5 — הצב זז לבד: אנימציה עם טיימר (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L05-turtle-moves-by-itself-homework-he.docx`](../assessment/L05-turtle-moves-by-itself-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L05-turtle-moves-by-itself-notes.md`](L05-turtle-moves-by-itself-notes.md)) ועל [`Timer_Reference.py`](solutions/Timer_Reference.py), בתרחישים שונים מהמעבדה ([`L05-turtle-moves-by-itself-lab-key-he.md`](L05-turtle-moves-by-itself-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — ספירה בלתי פוסקת · 25 נק׳

```python
count = 0


def count_up():
    global count
    count = count + 1
    print(count)
    turtle.ontimer(count_up, 1000)


count_up()
turtle.done()
```

ניקוד: 15 נק׳ על `global count` יחד עם `count = count + 1` והדפסתו, 10 נק׳ על `turtle.ontimer(count_up, 1000)` שמתזמן שוב לתמיד. טעות נפוצה: `count = 0` בתוך `count_up` במקום מחוץ לה כמשתנה גלובלי — מאפס את המונה בכל קריאה, ומדפיס תמיד 1.

## 2 — קפיצה לא סימטרית · 30 נק׳

```python
dx = 10


def bounce_x():
    global dx
    turtle.setx(turtle.xcor() + dx)
    if turtle.xcor() >= 300 or turtle.xcor() <= -100:
        dx = -dx
    turtle.ontimer(bounce_x, 30)


bounce_x()
turtle.done()
```

ניקוד: 15 נק׳ על בדיקת שני הגבולות הלא-סימטריים הנכונים (300 ו--100, לא אותו מרחק משני הצדדים), 15 נק׳ על `global dx`, `dx = -dx` ו-`turtle.ontimer(bounce_x, 30)` לתמיד. **שימו לב לצעד:** `dx` חייב לחלק בדיוק את המרחק מ-0 לכל גבול (300 ו--100 הם שניהם כפולות של 10) — עם `dx = 8` (כמו שהיה כאן קודם) הצב מגיע בדיוק ל-304 לפני שהתנאי `> 300` מתקיים בכלל, ו"לא יוצא מהגבול" נשבר. עם `dx = 10` והתנאי `>=`/`<=` הצב עוצר בדיוק על 300 ו--100, בלי לחרוג. טעות נפוצה: העתקת הגבולות הסימטריים מדוגמת השיעור (`-200`/`200`) במקום הגבולות השונים שהשאלה דורשת, או בחירת `dx` שלא מחלק את המרחק בדיוק.

## 3 — עצירה עם מונה צעדים · 35 נק׳

```python
steps = 0
running = True


def move_and_count():
    global steps
    turtle.forward(5)
    steps = steps + 1
    if running:
        turtle.ontimer(move_and_count, 30)


def stop_and_report():
    global running
    running = False
    print("Steps:", steps)


turtle.listen()
turtle.onkey(stop_and_report, "p")
move_and_count()
turtle.done()
```

ניקוד: 15 נק׳ על `steps = steps + 1` בתוך `move_and_count` (מתעדכן בכל קריאה, לא רק פעם אחת), 10 נק׳ על `stop_and_report` ש-`p` מחברים אליה ושמשנה `running` ל-`False`, 10 נק׳ על הדפסת `steps` באותה פונקציה, ברגע העצירה. טעות נפוצה: עדכון `steps` בתוך `stop_and_report` במקום בתוך `move_and_count` — המונה אז נשאר תמיד 0 או 1.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה (שרשרת טיימר בודדת, בלי דגל עצירה). שאלות 2–3 דורשות הבחנה בין גבולות לא-סימטריים לבין הגבולות הסימטריים המוכרים מהשיעור, ובין המקום הנכון לעדכן מונה (בתוך פונקציית הצעד, לא בתוך פונקציית העצירה).
