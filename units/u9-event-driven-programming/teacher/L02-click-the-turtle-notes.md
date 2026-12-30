# Unit 9.2 — Event-Driven Programming

## Grade 7 / Python A · Lesson Strategy v1
### Topic: Click the Turtle — `onclick`, x and y, State between Clicks

**Taught on Sun 30 May 2027 (post-exam schedule, decided 2026-12-30), sharing its meeting with a trimmed 9.1 intro first. 9.2 is the first concrete, hands-on example of the event/listener/response idea and should get most of the 90 minutes. See `course-map.md`'s post-exam mapping table.**

**Status:** Approved by the teacher  
**Duration:** 90 minutes  
**Structure:** 45 min Knowledge + Guided Practice, then 45 min Lab  
**Minutes (theory / practice):** 45 / 45  
**Current tool:** Thonny  
**Source of inspiration:** the teacher's draft `unit9_meeting2_turtle_click_final.pptx` (the listener warm-up, a click changes the color, clicking outside the turtle, `stamp` on a click, the blue/orange toggle and its trace, the size toggle with `big = not big`, the code checklist kept; the two-turtle slide dropped, because the course uses one turtle in the main flow; `+=` shown only as recognition; the lab challenge is a module-to-object-style translation)  
**Tool-dependence rule:** Keep lesson content IDE-neutral. Any tool-specific instruction must be isolated and labeled **Tool Note – Thonny**.

---

## 1. Position in Unit 9

| Meeting | Focus | Theory / practice minutes |
|---|---|---|
| 9.1 | why event-driven: event → listener → response; the event loop; first click | 45 / 45 |
| **9.2 (this)** | **clicking the turtle: `turtle.onclick`, x and y, state kept between clicks** | 45 / 45 |
| 9.3 | clicking the screen: `turtle.onscreenclick`, `goto`, stamps, a click counter | 0 / 90 |
| 9.4 | keyboard: `turtle.listen`, `turtle.onkey`, four directions, borders | 45 / 45 |
| 9.5 | animation with a timer: `turtle.ontimer`, speed, bounce, stop and start | 45 / 45 |
| 9.6 | final project: a game with keys, a click and a timer; unit checkpoint | 0 / 90 |

---

## 2. Official Scope Used in This Meeting

| Official goal / concept (python-a.pdf p.18–19) | Covered here |
|---|---|
| 1. Know and implement a mouse click on a character | ✅ all tasks |
| Teaching: register a character with a listener for a mouse click | ✅ |
| 2 (first look). Registering the character vs registering the screen, in the exam's object style (`player.onclick`, `wn.mainloop`) | ✅ Task 3, the translation task |

Official topic and minutes: "mouse click events" — 45 theory + 45 practice.

---

## 3. Lesson Goal

**`turtle.onclick` responds only to a click on the turtle; a variable that must survive between clicks lives outside the function and is changed with `global`.**

---

## 4. Core Mental Models

- **The signature:** a click response always has `(x, y)`, even if it does not use them.
- **Only the turtle:** a click on an empty part of the window does nothing (that is 9.3).
- **State:** `current`, `big` or a counter is kept outside the function; the response reads and changes it with `global` (Unit 8.4).
- **`big = not big`** flips a Boolean (`not` is taught in Unit 4).
- **Even or odd click:** `count % 2 == 0` (the `%` of Unit 3).
- **`size += 2`** means `size = size + 2`: recognition only (introduced in 5.1); the long form stays the main form.
- **Exam (object) style:** `wn = turtle.Screen()`, `player = turtle.Turtle()`, `player.onclick(f)`, `wn.mainloop()` — the same program as the module style, so reading it is a translation, not new material.

---

# 5. First 45 Minutes — Knowledge + Guided Practice

| Clock | Activity |
|---|---|
| 0–1 | Title: Click the Turtle |
| 1–4 | **Warm-up:** which line registers the listener, and which keeps the window listening? |
| 4–6 | Answer: `turtle.onclick(...)` registers; `turtle.done()` keeps listening |
| 6–13 | A click changes the color: `change_color(x, y)` |
| 13–17 | **Try it:** click the turtle, then an empty spot — what happens? |
| 17–19 | Answer: only a click on the turtle is caught |
| 19–25 | Using x and y: print them, `stamp()` |
| 25–32 | State between clicks: `current = "blue"`, `global current`, toggle |
| 32–36 | **Trace:** three clicks from `blue` |
| 36–38 | Answer: orange, blue, orange |
| 38–44 | `big = not big` (the Unit 4 `not`, a one-minute reminder) and `shapesize`; two worked lines (2 min): `if count % 2 == 0:` for an even or odd click, and `size += 2` means `size = size + 2`; code checklist: `(x, y)`, the name without `()`, `turtle.done()` at the end |
| 44–45 | Lab missions |

---

# 6. Second 45 Minutes — Lab

Starter: [`TurtleClick_Starter.py`](../exercises/TurtleClick_Starter.py). Reference: [`TurtleClick_Reference.py`](solutions/TurtleClick_Reference.py).

## 45–51 — Warm-up: an error at the click

```python
# Warm-up: click the turtle. It should turn red. Why is there an error?
import turtle


def change_color():
    turtle.color("red")


turtle.shape("turtle")
turtle.onclick(change_color)
turtle.done()
```

At the click: `TypeError: change_color() takes 0 positional arguments but 2 were given`. Fix: `def change_color(x, y):`.

## 51–61 — Task 1: `toggle_color(x, y)`

Blue ↔ orange on every click, with `global current`.

## 61–71 — Task 2: `toggle_size(x, y)`

`big = not big`; `shapesize(3)` or `shapesize(1)`.

## 71–79 — Task 3 (challenge): translate to the exam style (8 min)

The exam aid writes the same click program with objects. Rewrite `toggle_color` so that the character and the window are objects:

```python
import turtle

wn = turtle.Screen()
player = turtle.Turtle()
current = "blue"


def toggle_color(x, y):
    global current
    if current == "blue":
        current = "orange"
    else:
        current = "blue"
    player.color(current)


player.shape("turtle")
player.color(current)
player.onclick(toggle_color)
wn.mainloop()
```

Rules of the translation: `turtle.color(...)` becomes `player.color(...)`; `turtle.onclick(f)` becomes `player.onclick(f)` (the character is the listener); `turtle.done()` becomes `wn.mainloop()`. Reference: `task_3()` in `TurtleClick_Reference.py`.

## 79–82 — Compare and share (3 min)

Which line registers the **character** (`player.onclick`) and which would register the **screen** (`wn.onclick`, 9.3)? Which style is easier to read in the exam? `step_forward(x, y)` (move 40 per click, `Arrived` after 5 clicks) is take-home; reference `task_3_home()`.

## 82–85 — Document and save

Save As `G7_U9_M2_TurtleClick_<Name>.py`.

## 85–90 — Exit check

1. What does `turtle.onclick` respond to? (a click on the turtle)
2. Why does the response get x and y? (the click event sends its coordinates)
3. When is `global` needed? (to change an outside variable inside the response)

---

# 7. Misconception Risks

| Misconception | Correction |
|---|---|
| A click anywhere triggers `turtle.onclick` | Only a click on the turtle |
| The toggle variable can live inside the function | It would start again at every click |
| Without `(x, y)` the function still works | Python sends two values: `TypeError` |
| `player.onclick(f)` and `wn.onclick(f)` do the same | The character catches only a click on it; the screen (`wn`) catches a click anywhere (9.3) |

---

# 8. Assessment Evidence (formative)

- Toggle trace
- The warm-up `TypeError` explained
- Exit check
