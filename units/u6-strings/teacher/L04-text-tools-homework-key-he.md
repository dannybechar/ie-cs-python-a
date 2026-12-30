# מפתח למורה · שיעורי בית: יחידה 6.4 — כלים לטקסט: פעולות על מחרוזות ונקודת ביקורת (80 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-text-tools-homework-he.docx`](../assessment/L04-text-tools-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L04-text-tools-notes.md`](L04-text-tools-notes.md)) ועל [`Methods_Reference.py`](solutions/Methods_Reference.py), בתרחישים שונים מהמעבדה ([`L04-text-tools-lab-key-he.md`](L04-text-tools-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** אין כאן שאלת Turtle — ההרחבה שבמעבדה נשארת שם בלבד.

## 1 — ספירה ואותיות קטנות · 20 נק׳

```python
def animal_report():
    word = input("Word: ")
    print(len(word))
    print(word.lower().count("f"))
```

ניקוד: 10 נק׳ על `len(word)`, 10 נק׳ על `word.lower().count("f")` (לא `word.count("f")` בלבד — מפספס אותיות גדולות). עם `Giraffe` התוצאה היא 7, 2. טעות נפוצה: ספירה בלי `lower()`.

## 2 — find עם מאיפה להתחיל · 25 נק׳

```python
def find_from():
    text = input("Sentence: ")
    print(text.find("at"))
    print(text.find("at", 10))
```

ניקוד: 12 נק׳ על `text.find("at")`, 13 נק׳ על `text.find("at", 10)` (הפרמטר השני — מאיפה להתחיל לחפש). עם `The cat sat on the mat` התוצאה היא 5 ואז 20. טעות נפוצה: חיפוש של מחרוזת באורך שגוי (למשל `"a"` במקום `"at"`), ששובר את מספרי האינדקסים.

## 3 — בדיקת כרטיס · 35 נק׳

```python
def ticket_check():
    code = input("Code: ")
    if len(code) == 5 and code[:3].isdigit() and code[3:].isalpha():
        print("Valid")
    else:
        print("Invalid")
```

ניקוד: 9 נק׳ על `len(code) == 5`, 9 נק׳ על `code[:3].isdigit()`, 9 נק׳ על `code[3:].isalpha()`, 8 נק׳ על חיבור שלושת התנאים ב-`and` והדפסה נכונה. עם `123AB` התוצאה היא `Valid`; עם `12AB5` התוצאה היא `Invalid`; עם `123ABC` (6 תווים) התוצאה היא `Invalid` — בלי בדיקת האורך, שני התנאים האחרים עדיין מתקיימים גם עם קוד ארוך/קצר מדי. טעות נפוצה: בדיקת `isdigit`/`isalpha` על כל המחרוזת במקום על חלקים שלה (דורש את החיתוך מ-6.3), או השמטת בדיקת האורך לגמרי.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה. שאלות 2–3 דורשות שימוש מדויק בפרמטר השני של `find` ובשילוב חיתוך עם `isdigit`/`isalpha`.
