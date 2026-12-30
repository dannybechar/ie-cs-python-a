# מפתח למורה · מעבדה: יחידה 6.2 — מחרוזות: בונים הודעות (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L02-building-messages-lab-he.docx`](../assessment/L02-building-messages-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L02-building-messages-notes.md`](L02-building-messages-notes.md)) ועל [`Operators_Reference.py`](solutions/Operators_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** `count()` ושאר פעולות המחרוזת (`upper`, `replace` וכדומה) אינן נלמדות עדיין ואינן מופיעות כאן.

## 1 — תעודת זהות קצרה · 15 נק׳

```python
def id_card():
    name = input("Name: ")
    age = int(input("Age: "))
    print(name + " is " + str(age))
```

ניקוד: 5 נק׳ על קליטת השם והגיל (הגיל כ-`int`), 10 נק׳ על השרשור `name + " is " + str(age)` — חובה `str(age)`, אי אפשר לשרשר `int` ישירות למחרוזת. עם `Noa` ו-13: `Noa is 13`. טעות נפוצה: `name + " is " + age` בלי `str()` — גורם ל-`TypeError`.

## 2 — חזרה וקו הפרדה · 15 נק׳

```python
def repeat_line():
    word = input("Word: ")
    n = int(input("n: "))
    print(word * n)
    print("-" * 10)
```

ניקוד: 10 נק׳ על `word * n` (כפל מחרוזות, לא `word + word + ...`), 5 נק׳ על `"-" * 10`. עם `ab` ו-3: `ababab`, ואז `----------`. טעות נפוצה: `word + n` — מנסים לחבר מחרוזת למספר במקום לכפול.

## 3 — האם המילה מופיעה במשפט? · 20 נק׳

```python
def contains_check():
    sentence = input("Sentence: ")
    search = input("Search word: ")
    print(search in sentence)
    print(search not in sentence)
```

ניקוד: 10 נק׳ על `search in sentence`, 10 נק׳ על `search not in sentence` (ההפך המדויק של התוצאה הראשונה). עם `I love Python` ו-`love`: `True`, ואז `False`. טעות נפוצה: משתמשים ב-`==` במקום `in` — בודק שוויון מלא למשפט כולו, לא הכלה של מילה בתוכו.

## 4 — רק הספרות · 25 נק׳

```python
def digits_only():
    text = input("Text: ")
    result = ""
    for char in text:
        if char in "0123456789":
            result = result + char
    print(result)
```

ניקוד: 5 נק׳ על `result = ""` לפני הלולאה, 10 נק׳ על `for char in text:` ובדיקה `if char in "0123456789":`, 10 נק׳ על הצבירה `result = result + char` בתוך התנאי. עם `a1b2c3`: `123`. טעות נפוצה: `result = 0` (כמו מונה) במקום `result = ""` — `0 + "1"` גורם ל-`TypeError`.

## 5 — בדיקת קוד כרטיס · 25 נק׳

```python
def ticket_code():
    code = input("Code: ")
    if len(code) == 6 and "T" in code:
        print("Valid")
    else:
        print("Invalid")
```

ניקוד: 10 נק׳ על `len(code) == 6`, 10 נק׳ על `"T" in code`, 5 נק׳ על חיבור שני התנאים עם `and` מיחידה 4.3. עם `T12345`: `Valid`; עם `12345`: `Invalid` (אורך שגוי); עם `A12345`: `Invalid` (אין `T`). טעות נפוצה: `"t" in code` באות קטנה — אותיות גדולות וקטנות שונות זו מזו.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~56, ממוצע ~79, מצטיין ~98. שאלות 1–2 בודקות `+`/`str()` ו-`*` בנפרד. שאלה 3 בודקת `in`/`not in`. שאלות 4–5 משלבות לולאה על תווים, צבירת מחרוזת ו-`in`/`and` יחד — נקודת המבחן המרכזית של המעבדה הזו.
