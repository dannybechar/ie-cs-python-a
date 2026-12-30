# מפתח למורה · מעבדה: יחידה 6.3 — חותכים את ההודעה: חיתוך מחרוזות (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-cutting-the-message-lab-he.docx`](../assessment/L03-cutting-the-message-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L03-cutting-the-message-notes.md`](L03-cutting-the-message-notes.md)) ועל [`Slicing_Reference.py`](solutions/Slicing_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** **שימו לב:** זהו מפגש ממוזג עם 6.4 (ראו `L03-cutting-the-message-notes.md` ו-`course-map.md`) — 6.3 עדיין מקבל את מלוא 45/45 הדקות שלו, ללא קיצור.

## 1 — חיתוך עם תחום · 15 נק׳

```python
def ranged_slice():
    word = input("Word: ")
    print(word[2:6])
```

ניקוד: 10 נק׳ על `word[2:6]` (לא `word[2:5]` — end לא נכלל, אז כדי לכלול אינדקס 5 העצירה היא 6), 5 נק׳ על קליטת המילה מהמשתמש. עם `chocolate` התוצאה היא `ocol`. טעות נפוצה: `word[2:5]` — מפספס את אינדקס 5.

## 2 — חיתוך בלי גבולות · 20 נק׳

```python
def no_bounds():
    word = input("Word: ")
    print(word[:4])
    print(word[4:])
```

ניקוד: 10 נק׳ על `word[:4]` (ארבעת התווים הראשונים), 10 נק׳ על `word[4:]` (משם ועד הסוף). עם `elephant` התוצאה היא `elep` ואז `hant`. טעות נפוצה: `word[0:4]` במקום `word[:4]` — תקין באותה מידה, לא להוריד נקודות על כך; רק `word[:5]`/`word[5:]` (היסט שגוי) נחשב טעות.

## 3 — צעד וכיוון הפוך · 20 נק׳

```python
def skip_letters():
    word = input("Word: ")
    print(word[::3])
    print(word[::-1])
```

ניקוד: 10 נק׳ על `word[::3]` (צעד 3, בלי start/end), 10 נק׳ על `word[::-1]` (הופכת). עם `basketball` התוצאה היא `bkbl` ואז `llabteksab`. טעות נפוצה: `word[0:len(word):3]` — מתקבל (אותה תוצאה), אין צורך לדרוש את הצורה הקצרה.

## 4 — אינדקסים שליליים · 25 נק׳

```python
def trim_sides():
    word = input("Word: ")
    print(word[-3:])
    print(word[:-1])
    print(word[2:-2])
```

ניקוד: 8 נק׳ על `word[-3:]`, 8 נק׳ על `word[:-1]`, 9 נק׳ על `word[2:-2]`. עם `keyboard` התוצאה היא `ard`, `keyboar`, `yboa`. טעות נפוצה: `word[-3:0]` (end חיובי עם start שלילי — מחזיר מחרוזת ריקה), או בלבול בין הצעד `-1` לגבול `-1`.

## 5 — פלינדרום · 20 נק׳

```python
def is_palindrome():
    word = input("Word: ")
    if word == word[::-1]:
        print("Palindrome")
    else:
        print("Not palindrome")
```

ניקוד: 10 נק׳ על `word[::-1]` בתוך ההשוואה, 10 נק׳ על ההדפסה הנכונה (`Palindrome`/`Not palindrome`) בשתי התוצאות. עם `level` ו-`radar` — `Palindrome`; עם `piano` ו-`mars` — `Not palindrome`. טעות נפוצה: השוואה לא תקינה (למשל השוואת אורך בלבד).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~98. שאלות 1–2 הכי נגישות (חיתוך בסיסי עם/בלי גבולות). שאלות 3–5 דורשות הבחנה בין צעד לבין גבול, ושימוש נכון באינדקסים שליליים — נקודת המבחן המרכזית של המעבדה הזו.
