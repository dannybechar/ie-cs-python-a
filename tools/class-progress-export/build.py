"""Export the course for offline/local use, organized by syllabus unit, plus a
per-class progress dashboard.

    python -I tools/class-progress-export/build.py                 # default: ~/Downloads/2027_IE_ME/python-a
    python -I tools/class-progress-export/build.py --out DIR        # write elsewhere

This never touches the repository's own `units/` tree (that stays the source of
truth). It writes unit-named folders alongside whatever is already under
`~/Downloads/2027_IE_ME/python-a/` (including older per-lesson date folders,
`YYYYMMDD`, from earlier exports) -- those names never collide with a unit
folder's `u<N>-<slug>` name, so nothing existing is overwritten or removed:

    <out>/<unit-dir>/...              one folder per unit (copied from units/<unit-dir>)
    <out>/README.md                   unit -> meeting index
    <out>/grade7-progress.html        editable per-class progress dashboard
    <out>/grade8-progress.html        (same data, independent local edits/localStorage)

The meeting list (id, date, unit, files, starting status) is hand-maintained
below from course-map.md / class-progress.md; update both when the plan changes.
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UNITS_SRC = ROOT / "units"
DEFAULT_OUT = Path.home() / "Downloads" / "2027_IE_ME" / "python-a"

UNIT_TITLES = {
    "u0-environment-setup": "יחידה 0 — סביבת עבודה",
    "u1-introduction-python": "יחידה 1 — מבוא לפייתון",
    "u2-turtle-graphics": "יחידה 2 — Turtle וגרפיקה",
    "u3-variables-io-arithmetic": "יחידה 3 — משתנים, קלט/פלט וחשבון",
    "u4-conditional-execution": "יחידה 4 — ביצוע מותנה",
    "u5-loops": "יחידה 5 — לולאות",
    "u6-strings": "יחידה 6 — מחרוזות",
    "u7-algorithmic-problems": "יחידה 7 — בעיות אלגוריתמיות",
    "u8-functions-parameters": "יחידה 8 — פונקציות עם פרמטרים",
    "u9-event-driven-programming": "יחידה 9 — תכנות מונחה אירועים",
}

# One row per built meeting (taught-so-far rows, then the P1-P13 exam-first plan).
# status: "done" | "next" | "planned" -- the same starting point for both classes
# today (30 Dec 2026); each class's HTML is then edited independently from here on.
MEETINGS = [
    dict(id="0.1", date="2026-10-04", unit="u0-environment-setup", status="done",
         title="סביבת עבודה — התקנה, בדיקה ושמירה",
         files=[("שיעור", "lessons/L01-install-check-save.md"),
                ("לוח/מצגת", "lessons/L01-install-check-save.html"),
                ("מעבדה", "assessment/L01-install-check-save-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-install-check-save-homework-he.docx"),
                ("הערות למורה", "teacher/L01-install-check-save-notes.md")]),
    dict(id="1.1", date="2026-10-11", unit="u1-introduction-python", status="done",
         title="מבוא לפייתון — התוכנית הראשונה",
         files=[("שיעור", "lessons/L01-my-first-program.md"),
                ("לוח/מצגת", "lessons/L01-my-first-program.html"),
                ("מעבדה", "assessment/L01-my-first-program-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-my-first-program-homework-he.docx"),
                ("הערות למורה", "teacher/L01-my-first-program-notes.md")]),
    dict(id="2.1", date="2026-10-18", unit="u2-turtle-graphics", status="done",
         title="Turtle — תנועות ראשונות",
         files=[("שיעור", "lessons/L01-first-moves.md"),
                ("לוח/מצגת", "lessons/L01-first-moves.html"),
                ("מעבדה", "assessment/L01-first-moves-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-first-moves-homework-he.docx"),
                ("הערות למורה", "teacher/L01-first-moves-notes.md")]),
    dict(id="2.2", date="2026-10-25", unit="u2-turtle-graphics", status="done",
         title="Turtle — עט, מראה וחותמות",
         files=[("שיעור", "lessons/L02-pen-appearance-and-stamps.md"),
                ("לוח/מצגת", "lessons/L02-pen-appearance-and-stamps.html"),
                ("מעבדה", "assessment/L02-pen-appearance-and-stamps-lab-he.docx"),
                ("שיעורי בית", "assessment/L02-pen-appearance-and-stamps-homework-he.docx"),
                ("הערות למורה", "teacher/L02-pen-appearance-and-stamps-notes.md")]),
    dict(id="2.3", date="2026-11-01", unit="u2-turtle-graphics", status="done",
         title="Turtle — אתגר הגאומטריה",
         files=[("שיעור", "lessons/L03-geometry-challenge.md"),
                ("לוח/מצגת", "lessons/L03-geometry-challenge.html"),
                ("מעבדה", "assessment/L03-geometry-challenge-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-geometry-challenge-homework-he.docx"),
                ("הערות למורה", "teacher/L03-geometry-challenge-notes.md")]),
    dict(id="U2-test", date="2026-11-02", unit="u2-turtle-graphics", status="done",
         title="מבחן יחידה 2 (Turtle) — טופס A/B, 45 דק'",
         files=[("תיקיית מבחנים", "assessment")]),
    dict(id="2.4", date="2026-11-02", unit="u2-turtle-graphics", status="done",
         title="תוספת יחידה 2 — קואורדינטות וסימון הבחינה",
         files=[("שיעור", "lessons/L04-coordinates-and-exam-notation.md"),
                ("לוח/מצגת", "lessons/L04-coordinates-and-exam-notation.html"),
                ("מעבדה", "assessment/L04-coordinates-and-exam-notation-lab-he.docx"),
                ("שיעורי בית", "assessment/L04-coordinates-and-exam-notation-homework-he.docx"),
                ("הערות למורה", "teacher/L04-coordinates-and-exam-notation-notes.md")]),
    dict(id="3.1", date="2026-11-08", unit="u3-variables-io-arithmetic", status="done",
         title="משתנים, קלט/פלט וחשבון — משתנים, טיפוסים וקלט",
         files=[("שיעור", "lessons/L01-variables-io.md"),
                ("לוח/מצגת", "lessons/L01-variables-io.html"),
                ("מעבדה", "assessment/L01-variables-io-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-variables-io-homework-he.docx"),
                ("הערות למורה", "teacher/L01-variables-io-notes.md")]),
    dict(id="P1", date="2026-11-22", unit="u3-variables-io-arithmetic", status="done",
         title="3.2 מקלט לתוצאה — input() וחשבון (הרצאה)",
         files=[("שיעור", "lessons/L02-from-input-to-result.md"),
                ("לוח/מצגת", "lessons/L02-from-input-to-result/slides-draft-he.html"),
                ("הערות למורה", "teacher/L02-from-input-to-result-notes.md")]),
    dict(id="P1b", date="2026-11-29", unit="u3-variables-io-arithmetic", status="done",
         title="חזרה על יחידה 3 + מעבדה + חידון Q1",
         files=[("מעבדה", "assessment/L02-from-input-to-result-lab-he.docx"),
                ("שיעורי בית", "assessment/L02-from-input-to-result-homework-he.docx"),
                ("חידון Q1", "assessment/quiz-5q-nov29-he.html"),
                ("הערות למורה", "teacher/L02-from-input-to-result-notes.md")]),
    dict(id="P2", date="2026-12-13", unit="u4-conditional-execution", status="done",
         title="4.1 ביטויים בוליאניים — השוואות",
         files=[("שיעור", "lessons/L01-comparisons.md"),
                ("לוח/מצגת", "lessons/L01-comparisons.html"),
                ("מעבדה", "assessment/L01-comparisons-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-comparisons-homework-he.docx"),
                ("הערות למורה", "teacher/L01-comparisons-notes.md")]),
    dict(id="P2b", date="2026-12-20", unit="u4-conditional-execution", status="done",
         title="4.2 ביטויים בוליאניים — and / or / not",
         files=[("שיעור", "lessons/L02-connectives.md"),
                ("לוח/מצגת", "lessons/L02-connectives.html"),
                ("מעבדה", "assessment/L02-connectives-lab-he.docx"),
                ("שיעורי בית", "assessment/L02-connectives-homework-he.docx"),
                ("הערות למורה", "teacher/L02-connectives-notes.md")]),
    dict(id="P3", date="2026-12-27", unit="u4-conditional-execution", status="done",
         title="4.3 if, if/else — התנאי הפשוט (ללא מחשבים בהרצאה)",
         files=[("שיעור/לוח", "lessons/L03-if-else.md"),
                ("לוח/מצגת", "lessons/L03-if-else.html"),
                ("מעבדה", "assessment/L03-if-else-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-if-else-homework-he.docx"),
                ("הערות למורה", "teacher/L03-if-else-notes.md"),
                ("תשובות ללוח", "teacher/L03-if-else-board-answers.md")]),
    dict(id="P4", date="2027-01-03", unit="u4-conditional-execution", status="next",
         title="4.4 תנאים מורכבים, קינון, elif (ללא Turtle)",
         files=[("שיעור", "lessons/L04-compound-conditions.md"),
                ("לוח/מצגת", "lessons/L04-compound-conditions.html"),
                ("מעבדה", "assessment/L04-compound-conditions-lab-he.docx"),
                ("שיעורי בית", "assessment/L04-compound-conditions-homework-he.docx"),
                ("הערות למורה", "teacher/L04-compound-conditions-notes.md")]),
    dict(id="P5", date="2027-01-10", unit="u5-loops", status="planned",
         title="5.1 for/range (+ צעד מ-5.2) + חידון Q2 (יחידה 4)",
         files=[("שיעור 5.1", "lessons/L01-for-loops.md"),
                ("לוח/מצגת 5.1", "lessons/L01-for-loops.html"),
                ("שיעור 5.2 (צעד)", "lessons/L02-range-with-step.md"),
                ("מעבדה 5.1", "assessment/L01-for-loops-lab-he.docx"),
                ("שיעורי בית 5.1", "assessment/L01-for-loops-homework-he.docx"),
                ("מעבדה 5.2", "assessment/L02-range-with-step-lab-he.docx"),
                ("שיעורי בית 5.2", "assessment/L02-range-with-step-homework-he.docx"),
                ("חידון Q2", "../u4-conditional-execution/assessment/q2-quiz-he.html"),
                ("הערות למורה 5.1", "teacher/L01-for-loops-notes.md")]),
    dict(id="P6", date="2027-01-17", unit="u5-loops", status="planned",
         title="מעבדה משולבת (3–5) + מבחן T1, 45 דק'",
         files=[("הערות מעבדה", "teacher/p6-mixed-lab-notes.md"),
                ("מבחן T1", "assessment/t1-test-he.html"),
                ("מפתח T1", "teacher/t1-test-key-he.md")]),
    dict(id="P7", date="2027-01-24", unit="u7-algorithmic-problems", status="planned",
         title="משוב T1 + 7.1 תבנית המונה",
         files=[("שיעור", "lessons/L01-how-many-times.md"),
                ("לוח/מצגת", "lessons/L01-how-many-times.html"),
                ("מעבדה", "assessment/L01-how-many-times-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-how-many-times-homework-he.docx"),
                ("הערות למורה", "teacher/L01-how-many-times-notes.md")]),
    dict(id="P8", date="2027-01-31", unit="u7-algorithmic-problems", status="planned",
         title="7.2 צובר — סכום, ממוצע, מינימום ומקסימום",
         files=[("שיעור", "lessons/L02-sum-average-and-extremes.md"),
                ("לוח/מצגת", "lessons/L02-sum-average-and-extremes.html"),
                ("מעבדה", "assessment/L02-sum-average-and-extremes-lab-he.docx"),
                ("שיעורי בית", "assessment/L02-sum-average-and-extremes-homework-he.docx"),
                ("הערות למורה", "teacher/L02-sum-average-and-extremes-notes.md")]),
    dict(id="P9", date="2027-02-07", unit="u8-functions-parameters", status="planned",
         title="פונקציות בתחום הבחינה (תוספת) + חידון Q3 (יחידה 7)",
         files=[("שיעור", "lessons/L00-functions-exam-scope.md"),
                ("לוח/מצגת", "lessons/L00-functions-exam-scope.html"),
                ("מעבדה", "assessment/L00-functions-exam-scope-lab-he.docx"),
                ("שיעורי בית", "assessment/L00-functions-exam-scope-homework-he.docx"),
                ("חידון Q3", "../u7-algorithmic-problems/assessment/q3-quiz-he.html"),
                ("הערות למורה", "teacher/L00-functions-exam-scope-notes.md")]),
    dict(id="P10", date="2027-02-14", unit="u5-loops", status="planned",
         title="מעבדה משולבת (3 תחנות כולל Turtle) + מבחן T2, 60 דק'",
         files=[("הערות מעבדה", "teacher/p10-mixed-lab-notes.md"),
                ("מבחן T2", "assessment/t2-test-he.html"),
                ("מפתח T2", "teacher/t2-test-key-he.md")]),
    dict(id="P11", date="2027-02-21", unit="u5-loops", status="planned",
         title="משוב T2 + חיזוק נושאים חלשים + תחנת Turtle קבועה",
         files=[("הערות (טיוטה)", "teacher/p11-t2-feedback-gap-closing-notes.md")]),
    dict(id="P12", date="2027-02-28", unit="u5-loops", status="planned",
         title="R1 — הדמיית חצי-בחינה (45 דק', כולל Turtle) + סקירה",
         files=[("הדמיה R1", "assessment/r1-rehearsal-he.html"),
                ("מפתח/סקירה R1", "teacher/r1-rehearsal-key-he.md")]),
    dict(id="P13", date="2027-03-07", unit="u5-loops", status="planned",
         title="R2 — הדמיית חצי-בחינה (45 דק', כולל Turtle) + דף עזר + לוגיסטיקה",
         files=[("הדמיה R2", "assessment/r2-rehearsal-he.html"),
                ("מפתח/סקירה R2", "teacher/r2-rehearsal-key-he.md")]),
    dict(id="FREE", date="2027-03-14", unit=None, status="planned",
         title="מפגש סיכום וחזרה אחרון (הוחלט 30.12.2026): דף עזר, לוגיסטיקת יום הבחינה, שאלות-בזק לפי פרק — הועבר הנה מ-P13. טרם נבנה.",
         files=[]),
    dict(id="EXAM", date="2027-03-15", unit=None, status="planned",
         title="🏆 מבחן המפמ\"ר בפייתון א'",
         files=[]),
    # Post-exam (16 meetings over 12 confirmed Sundays, mapping approved 2026-12-30;
    # materials built the same day). See course-map.md's post-exam mapping table.
    dict(id="5.3", date="2027-03-21", unit="u5-loops", status="planned",
         title="5.3 עד שהעבודה נגמרת — לולאת while",
         files=[("שיעור", "lessons/L03-until-the-job-is-done.md"),
                ("לוח/מצגת", "lessons/L03-until-the-job-is-done.html"),
                ("מצגת (טיוטה)", "lessons/L03-until-the-job-is-done/slides-draft-he.html"),
                ("מעבדה", "assessment/L03-until-the-job-is-done-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-until-the-job-is-done-homework-he.docx"),
                ("הערות למורה", "teacher/L03-until-the-job-is-done-notes.md")]),
    dict(id="5.4", date="2027-03-28", unit="u5-loops", status="planned",
         title="5.4 לולאות בתוך לולאות — קינון ונקודת ביקורת יחידה 5",
         files=[("שיעור", "lessons/L04-loops-inside-loops.md"),
                ("לוח/מצגת", "lessons/L04-loops-inside-loops.html"),
                ("מצגת (טיוטה)", "lessons/L04-loops-inside-loops/slides-draft-he.html"),
                ("מעבדה", "assessment/L04-loops-inside-loops-lab-he.docx"),
                ("שיעורי בית", "assessment/L04-loops-inside-loops-homework-he.docx"),
                ("הערות למורה", "teacher/L04-loops-inside-loops-notes.md")]),
    dict(id="6.1", date="2027-04-04", unit="u6-strings", status="planned",
         title="6.1 מחרוזות — len ואינדקסים",
         files=[("שיעור", "lessons/L01-strings-indexes.md"),
                ("לוח/מצגת", "lessons/L01-strings-indexes.html"),
                ("מצגת (טיוטה)", "lessons/L01-strings-indexes/slides-draft-he.html"),
                ("מעבדה", "assessment/L01-strings-indexes-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-strings-indexes-homework-he.docx"),
                ("הערות למורה", "teacher/L01-strings-indexes-notes.md")]),
    dict(id="6.2", date="2027-04-11", unit="u6-strings", status="planned",
         title="6.2 בונים הודעות — +, *, in ולולאה על תווים (אחרי כן: חופשת פסח)",
         files=[("שיעור", "lessons/L02-building-messages.md"),
                ("לוח/מצגת", "lessons/L02-building-messages.html"),
                ("מצגת (טיוטה)", "lessons/L02-building-messages/slides-draft-he.html"),
                ("מעבדה", "assessment/L02-building-messages-lab-he.docx"),
                ("שיעורי בית", "assessment/L02-building-messages-homework-he.docx"),
                ("הערות למורה", "teacher/L02-building-messages-notes.md")]),
    dict(id="6.3", date="2027-05-02", unit="u6-strings", status="planned",
         title="6.3 חותכים את ההודעה — חיתוך (slicing); אותו מפגש כמו 6.4",
         files=[("שיעור", "lessons/L03-cutting-the-message.md"),
                ("לוח/מצגת", "lessons/L03-cutting-the-message.html"),
                ("מצגת (טיוטה)", "lessons/L03-cutting-the-message/slides-draft-he.html"),
                ("מעבדה", "assessment/L03-cutting-the-message-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-cutting-the-message-homework-he.docx"),
                ("הערות למורה", "teacher/L03-cutting-the-message-notes.md")]),
    dict(id="6.4", date="2027-05-02", unit="u6-strings", status="planned",
         title="6.4 כלים לטקסט — פעולות על מחרוזות ונקודת ביקורת (מקוצר, אותו מפגש כמו 6.3)",
         files=[("שיעור", "lessons/L04-text-tools.md"),
                ("לוח/מצגת", "lessons/L04-text-tools.html"),
                ("מצגת (טיוטה)", "lessons/L04-text-tools/slides-draft-he.html"),
                ("מעבדה", "assessment/L04-text-tools-lab-he.docx"),
                ("שיעורי בית", "assessment/L04-text-tools-homework-he.docx"),
                ("הערות למורה", "teacher/L04-text-tools-notes.md")]),
    dict(id="7.3", date="2027-05-09", unit="u7-algorithmic-problems", status="planned",
         title="7.3 מטילים קוביה — מספרים אקראיים ונקודת ביקורת יחידה 7",
         files=[("שיעור", "lessons/L03-roll-the-dice.md"),
                ("לוח/מצגת", "lessons/L03-roll-the-dice.html"),
                ("מצגת (טיוטה)", "lessons/L03-roll-the-dice/slides-draft-he.html"),
                ("מעבדה", "assessment/L03-roll-the-dice-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-roll-the-dice-homework-he.docx"),
                ("הערות למורה", "teacher/L03-roll-the-dice-notes.md")]),
    dict(id="8.1", date="2027-05-16", unit="u8-functions-parameters", status="planned",
         title="8.1 למה פונקציות — הגדרה וקריאה (חזרה מקוצרת); אותו מפגש כמו 8.3",
         files=[("שיעור", "lessons/L01-why-functions.md"),
                ("לוח/מצגת", "lessons/L01-why-functions.html"),
                ("מצגת (טיוטה)", "lessons/L01-why-functions/slides-draft-he.html"),
                ("מעבדה", "assessment/L01-why-functions-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-why-functions-homework-he.docx"),
                ("הערות למורה", "teacher/L01-why-functions-notes.md")]),
    dict(id="8.3", date="2027-05-16", unit="u8-functions-parameters", status="planned",
         title="8.3 שולחים ערך — פרמטרים וארגומנטים (עיקר המפגש, אותו מפגש כמו 8.1)",
         files=[("שיעור", "lessons/L03-send-a-value.md"),
                ("לוח/מצגת", "lessons/L03-send-a-value.html"),
                ("מצגת (טיוטה)", "lessons/L03-send-a-value/slides-draft-he.html"),
                ("מעבדה", "assessment/L03-send-a-value-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-send-a-value-homework-he.docx"),
                ("הערות למורה", "teacher/L03-send-a-value-notes.md")]),
    dict(id="8.4", date="2027-05-23", unit="u8-functions-parameters", status="planned",
         title="8.4 מי מכיר את המשתנה — טווח הכרה, global ונקודת ביקורת יחידה 8",
         files=[("שיעור", "lessons/L04-who-knows-this-variable.md"),
                ("לוח/מצגת", "lessons/L04-who-knows-this-variable.html"),
                ("מצגת (טיוטה)", "lessons/L04-who-knows-this-variable/slides-draft-he.html"),
                ("מעבדה", "assessment/L04-who-knows-this-variable-lab-he.docx"),
                ("שיעורי בית", "assessment/L04-who-knows-this-variable-homework-he.docx"),
                ("הערות למורה", "teacher/L04-who-knows-this-variable-notes.md")]),
    dict(id="9.1", date="2027-05-30", unit="u9-event-driven-programming", status="planned",
         title="9.1 אירוע, מאזין, תגובה (פתיח מקוצר); אותו מפגש כמו 9.2",
         files=[("שיעור", "lessons/L01-event-listener-response.md"),
                ("לוח/מצגת", "lessons/L01-event-listener-response.html"),
                ("מצגת (טיוטה)", "lessons/L01-event-listener-response/slides-draft-he.html"),
                ("מעבדה", "assessment/L01-event-listener-response-lab-he.docx"),
                ("שיעורי בית", "assessment/L01-event-listener-response-homework-he.docx"),
                ("הערות למורה", "teacher/L01-event-listener-response-notes.md")]),
    dict(id="9.2", date="2027-05-30", unit="u9-event-driven-programming", status="planned",
         title="9.2 לוחצים על הצב — onclick, קואורדינטות ומצב (עיקר המפגש, אותו מפגש כמו 9.1)",
         files=[("שיעור", "lessons/L02-click-the-turtle.md"),
                ("לוח/מצגת", "lessons/L02-click-the-turtle.html"),
                ("מצגת (טיוטה)", "lessons/L02-click-the-turtle/slides-draft-he.html"),
                ("מעבדה", "assessment/L02-click-the-turtle-lab-he.docx"),
                ("שיעורי בית", "assessment/L02-click-the-turtle-homework-he.docx"),
                ("הערות למורה", "teacher/L02-click-the-turtle-notes.md")]),
    dict(id="9.3", date="2027-06-06", unit="u9-event-driven-programming", status="planned",
         title="9.3 לוחצים על המסך — קליקים וקואורדינטות; אותו מפגש כמו 9.4",
         files=[("שיעור", "lessons/L03-click-the-map.md"),
                ("לוח/מצגת", "lessons/L03-click-the-map.html"),
                ("מצגת (טיוטה)", "lessons/L03-click-the-map/slides-draft-he.html"),
                ("מעבדה", "assessment/L03-click-the-map-lab-he.docx"),
                ("שיעורי בית", "assessment/L03-click-the-map-homework-he.docx"),
                ("הערות למורה", "teacher/L03-click-the-map-notes.md")]),
    dict(id="9.4", date="2027-06-06", unit="u9-event-driven-programming", status="planned",
         title="9.4 נוהגים עם החצים — אירועי מקלדת; אותו מפגש כמו 9.3",
         files=[("שיעור", "lessons/L04-drive-with-the-arrows.md"),
                ("לוח/מצגת", "lessons/L04-drive-with-the-arrows.html"),
                ("מצגת (טיוטה)", "lessons/L04-drive-with-the-arrows/slides-draft-he.html"),
                ("מעבדה", "assessment/L04-drive-with-the-arrows-lab-he.docx"),
                ("שיעורי בית", "assessment/L04-drive-with-the-arrows-homework-he.docx"),
                ("הערות למורה", "teacher/L04-drive-with-the-arrows-notes.md")]),
    dict(id="9.5", date="2027-06-13", unit="u9-event-driven-programming", status="planned",
         title="9.5 הצב זז לבד — אנימציה עם טיימר",
         files=[("שיעור", "lessons/L05-turtle-moves-by-itself.md"),
                ("לוח/מצגת", "lessons/L05-turtle-moves-by-itself.html"),
                ("מצגת (טיוטה)", "lessons/L05-turtle-moves-by-itself/slides-draft-he.html"),
                ("מעבדה", "assessment/L05-turtle-moves-by-itself-lab-he.docx"),
                ("שיעורי בית", "assessment/L05-turtle-moves-by-itself-homework-he.docx"),
                ("הערות למורה", "teacher/L05-turtle-moves-by-itself-notes.md")]),
    dict(id="9.6", date="2027-06-20", unit="u9-event-driven-programming", status="planned",
         title="9.6 נקודת ביקורת סופית — משחק הסיכום (מקלדת + קליק + טיימר); סוף שנה",
         files=[("שיעור", "lessons/L06-final-checkpoint.md"),
                ("לוח/מצגת", "lessons/L06-final-checkpoint.html"),
                ("מצגת (טיוטה)", "lessons/L06-final-checkpoint/slides-draft-he.html"),
                ("מעבדה", "assessment/L06-final-checkpoint-lab-he.docx"),
                ("שיעורי בית", "assessment/L06-final-checkpoint-homework-he.docx"),
                ("הערות למורה", "teacher/L06-final-checkpoint-notes.md")]),
]

STATUS_LABEL = {"done": "✓ נלמד", "next": "▶ הבא בתור", "planned": "⏳ מתוכנן"}


def export_units(out_dir: Path) -> set[str]:
    used = {m["unit"] for m in MEETINGS if m["unit"]}
    for unit_dir in sorted(used):
        src = UNITS_SRC / unit_dir
        if not src.is_dir():
            print(f"skip (not found in repo): {unit_dir}")
            continue
        dst = out_dir / unit_dir
        shutil.copytree(src, dst, dirs_exist_ok=True)
        print(f"copied {src} -> {dst}")
    return used


def render_dashboard(grade: str, grade_label_he: str) -> str:
    rows_html = []
    for m in MEETINGS:
        unit = m["unit"]
        links = ""
        if unit:
            chips = "".join(
                f'<a class="chip" href="{unit}/{path}" target="_blank" rel="noopener">{label}</a>'
                for label, path in m["files"]
            )
            links = f'<div class="chips">{chips}<a class="chip unit" href="{unit}/" target="_blank" rel="noopener">תיקיית היחידה ↗</a></div>'
        unit_title = UNIT_TITLES.get(unit, "") if unit else ""
        rows_html.append(f'''
    <div class="row" data-id="{m['id']}" data-date="{m['date']}" data-status="{m['status']}">
      <div class="when">
        <b>{m['date']}</b>
        <span class="plan">{m['id']}</span>
        <span class="status-badge" title="לחצו להחלפת סטטוס">{STATUS_LABEL[m['status']]}</span>
      </div>
      <div class="what">
        <h4>{m['title']}</h4>
        <p class="unit-name">{unit_title}</p>
        {links}
        <div class="editable">
          <label>תאריך בפועל: <span class="actual-date" contenteditable="true" data-placeholder="טרם נלמד"></span></label>
          <label>הערות: <span class="note" contenteditable="true" data-placeholder="הערות למעקב..."></span></label>
        </div>
      </div>
    </div>''')

    return f"""<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>מעקב התקדמות — {grade_label_he} — פייתון א'</title>
<style>
  :root {{
    --bg:#f4f7fb; --ink:#1d2433; --muted:#5b6579; --card:#fff; --line:#dfe5f0;
    --brand:#4f46e5; --brand2:#06b6d4;
    --done:#15803d; --done-bg:#e8f8ee;
    --next:#ea7a00; --next-bg:#fff1dc;
    --planned:#5b6579; --planned-bg:#eef1f6;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink); font-family:"Segoe UI","Arial Hebrew",Arial,Tahoma,sans-serif; font-size:16px; line-height:1.5; }}
  header.hero {{ background:linear-gradient(135deg,#4f46e5 0%,#7c3aed 45%,#06b6d4 100%); color:#fff; padding:28px 16px 36px; text-align:center; }}
  header.hero h1 {{ margin:0 0 6px; font-size:clamp(22px,4vw,32px); }}
  header.hero p {{ margin:0; opacity:.95; }}
  .wrap {{ max-width:960px; margin:0 auto; padding:20px 16px 56px; }}
  .tl {{ display:grid; gap:10px; }}
  .row {{ display:grid; grid-template-columns:150px 1fr; background:var(--card); border:1px solid var(--line); border-radius:14px; overflow:hidden; box-shadow:0 3px 10px rgba(30,41,80,.07); }}
  .row .when {{ background:#eef1fb; padding:10px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:4px; text-align:center; }}
  .row .when b {{ font-size:15px; }}
  .row .when .plan {{ font-size:12px; color:var(--muted); font-weight:700; }}
  .row .what {{ padding:10px 16px 14px; }}
  .row .what h4 {{ margin:0 0 2px; font-size:17px; }}
  .row .unit-name {{ margin:0 0 6px; color:var(--muted); font-size:13.5px; }}
  .status-badge {{ cursor:pointer; user-select:none; border-radius:99px; padding:2px 10px; font-size:12.5px; font-weight:700; background:var(--planned-bg); color:var(--planned); }}
  .row[data-status="done"] .status-badge {{ background:var(--done-bg); color:var(--done); }}
  .row[data-status="next"] .status-badge {{ background:var(--next-bg); color:var(--next); }}
  .row[data-status="next"] {{ outline:3px solid var(--next); outline-offset:1px; }}
  .chips {{ display:flex; flex-wrap:wrap; gap:6px; margin:4px 0; }}
  .chip {{ background:#fff; border:1px solid var(--line); border-radius:99px; padding:3px 10px; font-size:13px; text-decoration:none; color:var(--brand); }}
  .chip.unit {{ color:var(--muted); border-style:dashed; }}
  .editable {{ display:flex; flex-wrap:wrap; gap:14px; margin-top:6px; font-size:13.5px; color:var(--muted); }}
  .editable span[contenteditable] {{ display:inline-block; min-width:90px; border-bottom:1px dashed var(--line); color:var(--ink); padding:0 2px; }}
  .editable span[contenteditable]:empty::before {{ content: attr(data-placeholder); color:var(--muted); }}
  .legend {{ display:flex; flex-wrap:wrap; gap:8px; margin:0 0 16px; font-size:13.5px; color:var(--muted); }}
  .note-top {{ background:var(--card); border:1px solid var(--line); border-radius:12px; padding:10px 14px; margin-bottom:16px; font-size:13.5px; color:var(--muted); }}
</style>
</head>
<body>
<header class="hero">
  <h1>מעקב התקדמות — {grade_label_he}</h1>
  <p>פייתון א' · לחצו על הסטטוס כדי להחליף, וכתבו תאריך בפועל/הערות — נשמר בדפדפן הזה</p>
</header>
<div class="wrap">
  <div class="note-top">עמוד זה נוצר על ידי <code>tools/class-progress-export/build.py</code> מתוך <code>course-map.md</code> ו-<code>class-progress.md</code>. עריכות כאן (סטטוס/תאריך בפועל/הערות) נשמרות מקומית בדפדפן (localStorage) ולא חוזרות לריפו — לעדכון קבוע בריפו ערכו את <code>class-progress.md</code>.</div>
  <div class="legend">
    <span>{STATUS_LABEL['done']}</span><span>{STATUS_LABEL['next']}</span><span>{STATUS_LABEL['planned']}</span>
  </div>
  <div class="tl">{''.join(rows_html)}
  </div>
</div>
<script>
(function () {{
  var GRADE = {grade!r};
  var KEY = 'pa_progress_' + GRADE;
  var ORDER = ['done', 'next', 'planned'];
  var LABEL = {{done: {STATUS_LABEL['done']!r}, next: {STATUS_LABEL['next']!r}, planned: {STATUS_LABEL['planned']!r}}};

  function load() {{ try {{ return JSON.parse(localStorage.getItem(KEY) || '{{}}'); }} catch (e) {{ return {{}}; }} }}
  function save(state) {{ try {{ localStorage.setItem(KEY, JSON.stringify(state)); }} catch (e) {{}} }}

  var state = load();
  document.querySelectorAll('.row[data-id]').forEach(function (row) {{
    var id = row.getAttribute('data-id');
    var s = state[id] || {{}};
    if (s.status) {{ row.setAttribute('data-status', s.status); }}
    var badge = row.querySelector('.status-badge');
    badge.textContent = LABEL[row.getAttribute('data-status')];
    var dateEl = row.querySelector('.actual-date');
    var noteEl = row.querySelector('.note');
    if (s.actualDate) dateEl.textContent = s.actualDate;
    if (s.note) noteEl.textContent = s.note;

    function persist() {{
      state[id] = {{
        status: row.getAttribute('data-status'),
        actualDate: dateEl.textContent.trim(),
        note: noteEl.textContent.trim()
      }};
      save(state);
    }}

    badge.addEventListener('click', function () {{
      var cur = ORDER.indexOf(row.getAttribute('data-status'));
      var next = ORDER[(cur + 1) % ORDER.length];
      row.setAttribute('data-status', next);
      badge.textContent = LABEL[next];
      persist();
    }});
    dateEl.addEventListener('blur', persist);
    noteEl.addEventListener('blur', persist);
  }});
}})();
</script>
</body>
</html>
"""


def render_readme(used_units: set[str]) -> str:
    lines = ["# Python A — by-unit export (generated, not the repo)", "",
             "Generated by `tools/class-progress-export/build.py` from the repo's `units/` tree.",
             "Re-run the script after the repo's materials change; do not hand-edit files in here.",
             "", "## Units included", ""]
    for unit_dir in sorted(used_units):
        lines.append(f"- [{UNIT_TITLES.get(unit_dir, unit_dir)}]({unit_dir}/) (`{unit_dir}/`)")
    lines += ["", "## Progress dashboards", "",
              "- [grade7-progress.html](grade7-progress.html)",
              "- [grade8-progress.html](grade8-progress.html)",
              "", "Each dashboard is edited independently (status/actual date/notes are saved in that browser's "
              "local storage); the permanent record stays `class-progress.md` in the repository."]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output folder (default: %(default)s)")
    args = parser.parse_args()

    out_dir = args.out
    out_dir.mkdir(parents=True, exist_ok=True)

    used_units = export_units(out_dir)

    (out_dir / "grade7-progress.html").write_text(render_dashboard("grade7", "כיתה ז׳"), encoding="utf-8")
    (out_dir / "grade8-progress.html").write_text(render_dashboard("grade8", "כיתה ח׳"), encoding="utf-8")
    (out_dir / "README.md").write_text(render_readme(used_units), encoding="utf-8")

    print(f"\nDone: {out_dir}")


if __name__ == "__main__":
    main()
