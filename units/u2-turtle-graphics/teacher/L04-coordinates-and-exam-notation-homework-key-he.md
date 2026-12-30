# מפתח למורה · שיעורי בית: תוספת ליחידה 2 — קואורדינטות וכתיבה בסגנון המבחן (100 נקודות, לשימוש פנימי של המורה בלבד)

**קובץ תלמיד:** [`../assessment/L04-coordinates-and-exam-notation-homework-he.docx`](../assessment/L04-coordinates-and-exam-notation-homework-he.docx) · **לא להפיץ קובץ זה לתלמידים.**

קובץ Word (`.docx`). המשך ישיר של [`L04-coordinates-and-exam-notation-lab-key-he.md`](L04-coordinates-and-exam-notation-lab-key-he.md) — אותו תחום תוכן, מספרים שונים. מבוסס על [`L04-coordinates-and-exam-notation-notes.md`](L04-coordinates-and-exam-notation-notes.md).

**הניקוד אינו מודפס על דף התלמיד.**

## 1 — קפיצה וקו · 35 נק׳

```python
turtle.penup()
turtle.goto(-60, -60)
turtle.pendown()
turtle.goto(60, -60)
```

ניקוד: 20 נק׳ על סדר נכון `penup → goto → pendown`, 15 נק׳ על קו שמצויר אל (60, ‑60). טעות נפוצה: לשכוח `pendown()` לפני הקו השני ולהישאר בלי קו מצויר כלל.

## 2 — ריבוע עם setx ו-sety · 35 נק׳

```python
turtle.setx(70)
turtle.sety(70)
turtle.setx(0)
turtle.sety(0)
```

ניקוד: 20 נק׳ על שימוש אך ורק ב-`setx`/`sety`, 15 נק׳ על ארבע הפקודות שסוגרות את הריבוע חזרה ל-(0, 0). טעות נפוצה: להשתמש ב-`goto` במקום `setx`/`sety`.

## 3 — מהמבחן לכיתה · 30 נק׳

```python
turtle.penup()
turtle.goto(-40, 0)
turtle.pendown()
turtle.forward(80)
```

ניקוד: 10 נק׳ על תרגום `pen.pu`/`pen.pd` ל-`turtle.penup`/`turtle.pendown`, 10 נק׳ על תרגום `pen.goto` ו-`pen.fd` לשמות הארוכים המקבילים, 10 נק׳ על סדר הפקודות הנכון. טעות נפוצה: לכתוב `turtle.goto(-40, 0)` לפני `turtle.penup()`, מה שהופך את הקפיצה לקו מצויר.

## פרופיל ציונים מתוכנן

תלמיד מתקשה ~68, ממוצע ~86, מצטיין ~100. שאלה 3 (תרגום) היא נקודת המבחן המרכזית של שיעורי הבית הזה.
