# מפתח למורה · שיעורי בית: יחידה 6.1 — מחרוזות: אורך ואינדקסים (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L01-strings-indexes-homework-he.docx`](../assessment/L01-strings-indexes-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L01-strings-indexes-notes.md`](L01-strings-indexes-notes.md)) ועל [`Strings_Reference.py`](solutions/Strings_Reference.py), בתרחישים שונים מהמעבדה ([`L01-strings-indexes-lab-key-he.md`](L01-strings-indexes-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** חיתוך (`slicing`) אינו נלמד עדיין.

## 1 — תו ראשון ותו אחרון · 25 נק׳

```python
def first_last():
    word = input("Word: ")
    print(word[0])
    print(word[-1])
```

ניקוד: 10 נק׳ על `word[0]`, 15 נק׳ על `word[-1]` (מתקבל גם `word[len(word) - 1]`). עם `Monday`: M, y. טעות נפוצה: `word[1]` במקום `word[0]` — שוכחים שהאינדקס הראשון הוא 0.

## 2 — איזו מילה ארוכה יותר? · 30 נק׳

```python
def length_compare():
    word1 = input("First word: ")
    word2 = input("Second word: ")
    print(len(word1))
    print(len(word2))
    if len(word1) > len(word2):
        print("First is longer")
    elif len(word2) > len(word1):
        print("Second is longer")
    else:
        print("Same length")
```

ניקוד: 5 נק׳ על קליטת שתי המילים, 10 נק׳ על הדפסת שני האורכים, 15 נק׳ על ההשוואה עם `if`/`elif`/`else` מיחידה 4.3 (מתקבל גם ניסוח אחר של אותה תוצאה). עם `cat` ו-`banana`: 3, 6, "Second is longer". טעות נפוצה: משווים את המילים עצמן (`word1 > word2`) במקום את האורכים שלהן.

## 3 — המילה הפוכה, אות אחרי אות · 35 נק׳

```python
def reverse_scan():
    word = input("Word: ")
    for i in range(1, len(word) + 1):
        print(word[-i])
```

ניקוד: 10 נק׳ על `range(1, len(word) + 1)` (מתחיל מ-1, לא מ-0, כי אין אינדקס שלילי `-0`), 25 נק׳ על `word[-i]` בתוך הלולאה, המדפיס את התווים בסדר הפוך. עם `cat`: t, a, c (כל אחד בשורה נפרדת). טעות נפוצה: `range(0, len(word))` עם `word[-i]` — נותן `word[0]` באיטרציה הראשונה (כי `-0` שווה ל-`0`) במקום `word[-1]`.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~55, ממוצע ~77, מצטיין ~97. שאלה 1 הכי נגישה. שאלה 2 משלבת אורך עם השוואה מיחידה 4. שאלה 3 דורשת הבנה שאין `-0`, ושטווח האינדקסים השליליים מתחיל ב-`-1` — נקודת המבחן המרכזית של שיעורי הבית האלה.
