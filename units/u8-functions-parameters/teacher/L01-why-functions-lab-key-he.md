# מפתח למורה · מעבדה: יחידה 8.1 — תזכורת, main ופירוק תוכנית (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L01-why-functions-lab-he.docx`](../assessment/L01-why-functions-lab-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), עמוד אחד. תוכן מבוסס על התוכנית המאושרת של המורה ([`L01-why-functions-notes.md`](L01-why-functions-notes.md)) ועל [`Functions_Reference.py`](solutions/Functions_Reference.py). כל שאלה היא קוד חדש שהתלמיד כותב ובודק במחשב — אין שאלת ניפוי באג. **הניקוד אינו מודפס על דף התלמיד.** שאלות 1–2 הן תרגול חוזר על תוכן שכבר נלמד בתוספת לקראת המבחן ([`L00-functions-exam-scope.md`](../lessons/L00-functions-exam-scope.md)) — ציפייה לביצוע מהיר ובטוח. שאלות 3–5 מתרגלות את מה שחדש במפגש זה: `main()`, קלט בתוך פונקציה בלי פרמטרים, ופונקציה שמזמנת פונקציה אחרת ב-Turtle. אין עדיין פרמטרים (8.3) ואין ערך מוחזר.

## 1 — ברוכים השבים (תזכורת) · 15 נק׳

```python
def welcome_back():
    print("Welcome")
    print("Ready to code")


welcome_back()
welcome_back()
```

ניקוד: 8 נק׳ על `def welcome_back():` עם שתי שורות ההדפסה הנכונות, 7 נק׳ על שני זימונים נפרדים (לא קריאה אחת בתוך לולאה — זה תקין גם כן, אבל לא נדרש). טעות נפוצה: הזחת הזימון כך שנראה כאילו הוא בתוך הפונקציה.

## 2 — סדר ההגדרה לא קובע סדר ריצה (תזכורת) · 15 נק׳

```python
def show_second():
    print("Second")


def show_first():
    print("First")


show_first()
show_second()
```

ניקוד: 8 נק׳ על שתי הפונקציות מוגדרות בסדר הנדרש בקובץ (`show_second` ראשונה, `show_first` שנייה), 7 נק׳ על זימון `show_first()` ולפניו `show_second()` באופן שמפיק את הפלט `First` ואז `Second` (כלומר הזימונים הפוכים לסדר ההגדרה). טעות נפוצה: לחשוב שסדר ההדפסה חייב להתאים לסדר ההגדרה בקובץ.

## 3 — main() לדוח · 20 נק׳

```python
def show_header():
    print("=== REPORT ===")


def show_footer():
    print("End of report")


def main():
    show_header()
    show_footer()


main()
```

ניקוד: 6 נק׳ על `show_header()`, 6 נק׳ על `show_footer()`, 5 נק׳ על `main()` שמזמנת את שתיהן **בסדר הנכון** בתוך גופה, 3 נק׳ על זימון יחיד של `main()` בתחתית הקובץ (לא זימון ישיר של שתי הפונקציות האחרות מחוץ ל-`main`). טעות נפוצה: זימון `show_header()` ו-`show_footer()` ישירות בסוף הקובץ, בלי לעבור דרך `main()`.

## 4 — פותחים תפריט עם קלט · 25 נק׳

```python
def ask_name():
    name = input("Name: ")
    print("Hi,", name)


def show_options():
    print("1. Start")
    print("2. Settings")
    print("3. Quit")


def main():
    ask_name()
    show_options()


main()
```

ניקוד: 8 נק׳ על `ask_name()` עם `input()` בתוך גוף הפונקציה (בלי פרמטר) והדפסה `"Hi,", name`, 8 נק׳ על `show_options()` עם שלוש השורות הנכונות, 6 נק׳ על `main()` שמזמנת את `ask_name()` ואז `show_options()`, 3 נק׳ על זימון יחיד של `main()`. טעות נפוצה: ניסיון להעביר את `name` כפרמטר בין הפונקציות — לא נדרש ולא נלמד עדיין (8.3).

## 5 — משולש מסתובב (Turtle) · 25 נק׳

```python
def draw_triangle():
    for i in range(3):
        turtle.forward(60)
        turtle.left(120)


def spin_triangle():
    for i in range(3):
        draw_triangle()
        turtle.right(120)


spin_triangle()
turtle.done()
```

ניקוד: 10 נק׳ על `draw_triangle()` (צלע 60, פנייה 120 מעלות, שלוש פעמים — מתקבל גם בלי לולאה, עם שלוש שורות חוזרות), 10 נק׳ על `spin_triangle()` שמזמנת את `draw_triangle()` שלוש פעמים עם `turtle.right(120)` בין הזימונים, 5 נק׳ על תשובה נכונה לשאלה "כמה צלעות?" — **9** (3 משולשים × 3 צלעות). טעות נפוצה: לשכוח את `turtle.right(120)` בין הזימונים ב-`spin_triangle()`, כך שהמשולשים מצטברים על אותה זווית.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~58, ממוצע ~80, מצטיין ~98. שאלות 1–2 הכי נגישות — תרגול חוזר, לא תוכן חדש. שאלות 3–4 מתרגלות `main()` כפונקציה שמארגנת זימונים, כולל קלט בתוך פונקציה בלי פרמטר. שאלה 5 (Turtle) דורשת מעקב מדויק אחרי הסיבוב בין הזימונים — נקודת המבחן המרכזית של המעבדה הזו.
