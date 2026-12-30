# מפתח למורה · שיעורי בית: יחידה 8.1 — תזכורת, main ופירוק תוכנית (90 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L01-why-functions-homework-he.docx`](../assessment/L01-why-functions-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. שלוש שאלות, לביצוע בבית על המחשב (לא בכיתה). תוכן מבוסס על אותה תוכנית מאושרת ([`L01-why-functions-notes.md`](L01-why-functions-notes.md)) ועל [`Functions_Reference.py`](solutions/Functions_Reference.py), בתרחישים שונים מהמעבדה ([`L01-why-functions-lab-key-he.md`](L01-why-functions-lab-key-he.md)). כל שאלה היא קוד חדש — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.**

## 1 — פתיחת משחק (תזכורת) · 20 נק׳

```python
def show_intro():
    print("=== GAME ===")
    print("Press Start")


show_intro()
show_intro()
```

ניקוד: 12 נק׳ על `def show_intro():` עם שתי שורות ההדפסה הנכונות, 8 נק׳ על שני זימונים נפרדים. טעות נפוצה: זימון יחיד במקום שניים.

## 2 — main() לחוקים ולפרסים · 35 נק׳

```python
def show_rules():
    print("No cheating")


def show_prizes():
    print("Prize: 100 points")


def main():
    show_rules()
    show_prizes()


main()
```

ניקוד: 10 נק׳ על `show_rules()`, 10 נק׳ על `show_prizes()`, 10 נק׳ על `main()` שמזמנת את שתיהן בסדר הנכון, 5 נק׳ על זימון יחיד של `main()` בתחתית הקובץ. טעות נפוצה: זימון `show_rules()` ו-`show_prizes()` ישירות, בלי `main()`.

## 3 — שני קווים כפולים (Turtle) · 35 נק׳

```python
def draw_line_pair():
    turtle.forward(50)
    turtle.right(90)
    turtle.forward(50)


def double_l():
    draw_line_pair()
    turtle.left(180)
    draw_line_pair()


double_l()
turtle.done()
```

ניקוד: 10 נק׳ על `draw_line_pair()` (שני קווים באורך 50, פנייה ימינה 90 מעלות ביניהם), 10 נק׳ על `double_l()` שמזמנת את `draw_line_pair()` פעמיים עם `turtle.left(180)` בין הזימונים, 15 נק׳ על תשובה נכונה לשאלה "כמה קווים?" — **4** (2 זוגות × 2 קווים). טעות נפוצה: לשכוח את `turtle.left(180)` בין הזימונים, כך שהזוג השני מצויר מעל הראשון.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~56, ממוצע ~79, מצטיין ~97. שאלה 1 הכי נגישה — תרגול חוזר. שאלות 2–3 מתרגלות `main()` וסיבוב ב-Turtle בין זימוני פונקציה — אותה נקודת מבחן כמו במעבדה, בתרגול נוסף.
