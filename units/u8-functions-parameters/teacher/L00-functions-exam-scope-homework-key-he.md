# מפתח למורה · שיעורי בית: תוספת לקראת המבחן — פונקציות בלי פרמטרים (45 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L00-functions-exam-scope-homework-he.docx`](../assessment/L00-functions-exam-scope-homework-he.docx) · **לא להפיץ לתלמידים.**

קובץ Word (`.docx`) חדש, בנוי לפי תקן העיצוב הקבוע (ללא מסגרות/קווים/זמן מודפס, שאלת כתיבת-קוד-חדש בלבד, לביצוע בבית). שלוש שאלות, בתרחישים שונים מהמעבדה ([`L00-functions-exam-scope-lab-key-he.md`](L00-functions-exam-scope-lab-key-he.md)) אך באותה רמת קושי: פונקציה בודדת שמזומנת כמה פעמים, שתי פונקציות ו-`main()` עם סדר זימון, ופונקציה עם קלט ומונה. אותו היקף מכוון וצר כמו בשיעור: הגדרה, זימון, סדר, שם פועל, תיעוד — **אין פרמטרים, אין ערך החזרה**.

## 1 — פונקציה שמזמנים פעמיים · 15 נק׳

```python
# Prints the recipe card
def show_recipe():
    print("Recipe: Pancakes")
    print("Serves: 4")


show_recipe()
show_recipe()
```

ניקוד: 5 נק׳ על הגדרה עם שם פועל מתאר, 5 נק׳ על הערת תיעוד מעליה, 5 נק׳ על שני זימונים נפרדים מחוץ להגדרה. טעות נפוצה: לשכפל את שתי שורות ההדפסה בתוך הפונקציה פעמיים במקום לזמן אותה פעמיים.

## 2 — שתי פונקציות ו-main · 15 נק׳

```python
# Prints the catalog title
def show_catalog():
    print("=== Catalog ===")


# Prints the contact line
def show_contact():
    print("Call: 03-1234567")


# Calls the two functions in the required order
def main():
    show_catalog()
    show_contact()


main()
```

ניקוד: 5 נק׳ על הגדרת שתי הפונקציות עם תיעוד, 10 נק׳ על `main()` שמזמנת אותן בסדר הנדרש (קודם הקטלוג, אחר כך פרטי הקשר). טעות נפוצה: לזמן את שתי הפונקציות ישירות בלי `main()`, או בסדר הפוך. ודאו שהפלט מתחיל ב-`=== Catalog ===` ורק אחר כך `Call: 03-1234567`.

## 3 — פונקציה עם קלט ומונה · 15 נק׳

```python
# Prints the numbers section title
def show_title():
    print("=== Numbers ===")


# Reads 5 numbers and prints how many are even
def show_even_count():
    even_count = 0
    for i in range(5):
        number = int(input("Number: "))
        if number % 2 == 0:
            even_count = even_count + 1
    print("Even:", even_count)


def main():
    show_title()
    show_even_count()


main()
```

ניקוד: 5 נק׳ על הגדרת שתי הפונקציות עם תיעוד, 5 נק׳ על המונה הנכון בתוך `show_even_count()` (אתחול לפני הלולאה, עדכון עם `% 2 == 0`, תבנית מיחידה 7.1), 5 נק׳ על `main()` שמזמנת את שתיהן בסדר הנדרש. טעות נפוצה: לשכוח שה-`for` חוזר 5 פעמים (לא 4 או 6). ודאו שהתלמיד קיבל `Even: 3` עם (4, 7, 10, 3, 8).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~25, ממוצע ~35, מצטיין ~45 (מתוך 45). שאלה 1 הכי נגישה (פונקציה אחת, הדפסה בלבד). שאלה 2 מוסיפה סדר זימון עם `main()`. שאלה 3 משלבת פונקציה עם תבנית מונה מיחידה 7.1 בתוך גוף הפונקציה — נקודת המבחן המרכזית של שיעורי הבית.
