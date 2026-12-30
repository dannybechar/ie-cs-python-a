# מפתח למורה · שיעורי בית: יחידה 6.3 — חותכים את ההודעה: חיתוך מחרוזות (75 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L03-cutting-the-message-homework-he.docx`](../assessment/L03-cutting-the-message-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L03-cutting-the-message-notes.md`](L03-cutting-the-message-notes.md)) ועל [`Slicing_Reference.py`](solutions/Slicing_Reference.py), בתרחישים שונים מהמעבדה ([`L03-cutting-the-message-lab-key-he.md`](L03-cutting-the-message-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — חיתוך עם תחום · 20 נק׳

```python
def ranged_slice():
    word = input("Word: ")
    print(word[1:5])
```

ניקוד: 15 נק׳ על `word[1:5]` (לא `word[1:4]` — end לא נכלל, אז כדי לכלול אינדקס 4 העצירה היא 5), 5 נק׳ על קליטת המילה. עם `mountain` התוצאה היא `ount`. טעות נפוצה: `word[1:4]` — מפספס את אינדקס 4.

## 2 — חיתוך בלי גבולות, צעד וכיוון הפוך · 25 נק׳

```python
def step_and_reverse():
    word = input("Word: ")
    print(word[::2])
    print(word[::-1])
```

ניקוד: 12 נק׳ על `word[::2]` (צעד 2, בלי start/end), 13 נק׳ על `word[::-1]`. עם `umbrella` התוצאה היא `ubel` ואז `allerbmu`. טעות נפוצה: `word[0::2]` — מתקבל (אותה תוצאה).

## 3 — אינדקסים שליליים · 30 נק׳

```python
def middle_part():
    word = input("Word: ")
    print(word[-4:])
    print(word[:-2])
    print(word[2:-2])
```

ניקוד: 10 נק׳ על `word[-4:]`, 10 נק׳ על `word[:-2]`, 10 נק׳ על `word[2:-2]`. עם `notebook` התוצאה היא `book`, `notebo`, `tebo`. טעות נפוצה: בלבול בין `word[:-2]` (בלי שני התווים האחרונים) לבין `word[-2:]` (רק שני התווים האחרונים).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~78, מצטיין ~97. שאלה 1 הכי נגישה. שאלות 2–3 דורשות הבחנה בין צעד לבין גבול שלילי, ובין `[:-2]` לבין `[-2:]`.
