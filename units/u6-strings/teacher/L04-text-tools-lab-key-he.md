# מפתח למורה · מעבדה: יחידה 6.4 — כלים לטקסט: פעולות על מחרוזות ונקודת ביקורת (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-text-tools-lab-he.docx`](../assessment/L04-text-tools-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L04-text-tools-notes.md`](L04-text-tools-notes.md)) ועל [`Methods_Reference.py`](solutions/Methods_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** **שימו לב:** זהו מפגש ממוזג עם 6.3 (ראו `L04-text-tools-notes.md` ו-`course-map.md`) — 6.3 קודם ומקבל עדיפות על מלוא 90 הדקות, ו-6.4 מקוצר בכיתה כדי להיכנס בזמן שנותר: נקודת הביקורת מצומצמת (פחות פריטים, לא סקירה מלאה). **שאלה 5 (`turtle.write`) הפכה לחובה, 30 Dec 2026** (סקירת כיסוי שנתי מלא — `turtle.write` הוא דרישה רשמית בתכנית הלימודים, לא רק תוספת שלא נבחנת ב-מיקוד מרץ): 10 הנקודות שלה נכללות כעת ב-100, לא בונוס בנפרד.

## 1 — דוח מילה · 25 נק׳

```python
def word_report():
    word = input("Word: ")
    print(len(word))
    print(word.lower().count("e"))
    print(word.upper())
```

ניקוד: 8 נק׳ על `len(word)`, 9 נק׳ על `word.lower().count("e")` (לא `word.count("e")` בלבד — מפספס אותיות גדולות), 8 נק׳ על `word.upper()`. עם `Elephant` התוצאה היא 8, 2, `ELEPHANT`. טעות נפוצה: ספירה בלי `lower()` קודם, כך ש-`E` הגדולה לא נספרת.

## 2 — find עם מאיפה להתחיל · 20 נק׳

```python
def find_from():
    text = input("Sentence: ")
    print(text.find("a"))
    print(text.find("a", 5))
```

ניקוד: 10 נק׳ על `text.find("a")`, 10 נק׳ על `text.find("a", 5)` (הפרמטר השני — מאיפה להתחיל לחפש). עם `banana split and a cake` התוצאה היא 1 ואז 5. טעות נפוצה: קריאה ל-`find` בלי פרמטר שני, ולכן קבלת אותה תוצאה פעמיים.

## 3 — בדיקת קוד מוצר · 25 נק׳

```python
def code_check():
    code = input("Code: ")
    if len(code) == 6 and code[:2].isalpha() and code[2:].isdigit():
        print("Valid")
    else:
        print("Invalid")
```

ניקוד: 6 נק׳ על `len(code) == 6`, 6 נק׳ על `code[:2].isalpha()`, 6 נק׳ על `code[2:].isdigit()`, 7 נק׳ על חיבור שלושת התנאים ב-`and` והדפסה נכונה. עם `AB1234` התוצאה היא `Valid`; עם `A1234Z` התוצאה היא `Invalid`; עם `AB12345` (7 תווים) התוצאה היא `Invalid` — בלי בדיקת האורך, `code[:2].isalpha()` ו-`code[2:].isdigit()` עדיין שתיהן `True` גם כשהקוד ארוך/קצר מדי, כי החיתוך פשוט מתעלם מהתווים העודפים. טעות נפוצה: בדיקת `isalpha`/`isdigit` על כל המחרוזת במקום על חלקים שלה (דורש את החיתוך מ-6.3), או השמטת בדיקת האורך לגמרי.

## 4 — replace וההחלפה הראשונה בלבד · 20 נק׳

```python
def replace_practice():
    text = input("Sentence: ")
    print(text.replace(",", ";"))
    print(text.replace("and", "&", 1))
```

ניקוד: 10 נק׳ על `text.replace(",", ";")`, 10 נק׳ על `text.replace("and", "&", 1)` (הפרמטר השלישי — כמה החלפות). עם `red, white, and blue, and green` התוצאה היא `red; white; and blue; and green` ואז `red, white, & blue, and green`. טעות נפוצה: `replace("and", "&")` בלי הפרמטר השלישי — מחליף את שתי ההופעות.

## 5 — כתיבה על מסך Turtle · 10 נק׳

```python
import turtle

def write_name():
    name = input("Name: ")
    turtle.hideturtle()
    turtle.write(name.upper(), align="center", font=("Arial", 24, "normal"))
    turtle.done()
```

ניקוד: 5 נק׳ על `name.upper()` בתוך `turtle.write(..., align="center")` — מחרוזת **מחושבת** מקלט, לא קבוע מוכן כמו `"Done"`, 5 נק׳ על `hideturtle()`. עם `maya` נכתב `MAYA` במרכז המסך. טעות נפוצה: כתיבת המילה כמו שהוקלדה, בלי `upper()`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–2 הכי נגישות. שאלה 3 דורשת שילוב של חיתוך (6.3) עם `isalpha`/`isdigit` — נקודת המבחן המרכזית של המעבדה הזו. שאלה 5 (`turtle.write`) הפכה לחובה 30 Dec 2026 — ראו הערה למעלה.
