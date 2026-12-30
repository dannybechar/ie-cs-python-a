# מפתח למורה · שיעורי בית: יחידה 4.4 — תנאי מורכב ותנאי מתגלגל (30 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-compound-conditions-homework-he.docx`](../assessment/L04-compound-conditions-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`), בנוי לפי תקן העיצוב הקבוע (ללא מסגרות/קווים/זמן מודפס/ניקוד מודפס, שאלת כתיבת-קוד-חדש בלבד). שלוש שאלות חדשות, שונות מתרחישי המעבדה ([`L04-compound-conditions-lab-he.docx`](../assessment/L04-compound-conditions-lab-he.docx)): `and`, `or` ו-`if` מקונן. **ללא Turtle וללא `not`**, כמו בשיעור ובמעבדה — הגיון ההחלטה נבדק רק באמצעות `and`/`or`/קינון/`elif`.

כל שאלה היא תרחיש מילולי ← התלמיד כותב קוד `if`/`elif`/`else` משלו. אין ערך "נכון" יחיד למשתנה הנבחר; בדקו את **מבנה התנאי**, לא את הערך הספציפי.

## 1 — קניה מקוונת · 10 נק׳

```python
balance = 100
stock = "yes"
if balance >= 50 and stock == "yes":
    print("Purchase approved")
else:
    print("Purchase denied")
```

ניקוד: 3 נק׳ על הגדרת שני המשתנים `balance` ו-`stock`, 7 נק׳ על תנאי מורכב יחיד עם `and` (לא `or`, לא שני `if` נפרדים). טעות נפוצה: `or` במקום `and` — זה מאשר רכישה גם כשהמלאי אזל, כל עוד יש יתרה. ודאו שהתלמיד בדק את שלושת המקרים: (100, yes) → `approved`, (30, yes) → `denied` (יתרה לא מספיקה), (100, no) → `denied` (אין מלאי).

## 2 — הרשאת כניסה · 10 נק׳

```python
role = "owner"
if role == "manager" or role == "owner":
    print("Access granted")
else:
    print("Access denied")
```

ניקוד: 3 נק׳ על הגדרת `role`, 7 נק׳ על תנאי מורכב עם `or` כאשר **כל צד הוא השוואה מלאה משלו** (`role == "manager" or role == "owner"`, לא `role == "manager" or "owner"`). טעות נפוצה: כתיבת הצד השני של ה-`or` בלי השוואה עצמאית — תזכורת מ-4.2 שחוזרת כאן בהקשר של `if`. ודאו שהתלמיד בדק את שלושת התפקידים וקיבל `granted` עבור `manager` ו-`owner`, ו-`denied` עבור `employee`.

## 3 — מועדון כושר · 10 נק׳

```python
age = 20
certificate = "no"
if age < 16:
    print("Age requirement not met")
else:
    if certificate != "yes":
        print("Certificate required")
    else:
        print("Registration approved")
```

ניקוד: 3 נק׳ על הגדרת שני המשתנים `age` ו-`certificate`, 7 נק׳ על המבנה: **`if` מקונן** (לא תנאי מורכב יחיד) — שני שערים נפרדים עם הודעת כישלון שונה לכל אחד. מתקבל גם פתרון עם `elif`, כל עוד ההודעות נשארות שלוש ונבדלות. טעות נפוצה: כתיבה כתנאי מורכב אחד (`if age >= 16 and certificate == "yes"`) — זה לא מבדיל בין "גיל לא מתאים" ל"חסר אישור רפואי". ודאו שהתלמיד הריץ את כל ארבעת המקרים: (14, yes) → `Age requirement not met`, (20, no) → `Certificate required`, (20, yes) → `Registration approved`, (16, yes) → `Registration approved` (גבול תחתון כלול).

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~16, ממוצע ~23, מצטיין ~29 (מתוך 30). שלוש השאלות קרובות בקושי ומתרגלות נדבך אחר מהשיעור (`and`, `or`, וקינון) בלי לחזור על אותם תרחישים או מספרים כמו המעבדה; שאלה 3 ממשיכה ישירות את תרגול הקינון החדש שנוסף למעבדה (שאלה 4 שם).
