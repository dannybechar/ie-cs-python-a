# Addendum (P9, exam-first re-plan) - reference solutions for the teacher.
# Functions without parameters, pulled forward from Unit 8 for the exam.
# No parameters, no return value, no Turtle - all deferred to the real Unit 8 meetings.
# One function per task (define -> call). Run ONE task at a time: remove the # from one call at the bottom.


# Warm-up: define first, then call
def show_title():
    print("=== GAME ===")


# Task 1: one function, called three times
def welcome():
    print("Welcome")
    print("Let's code")


# Task 2: a menu built from two functions, and main() that sets the order
def show_options():
    print("1. Play")
    print("2. Help")
    print("3. Exit")


def main_menu():
    show_title()
    show_options()


# Task 3: report card - naming and documentation are graded here
def show_header():
    print("=== Report Card ===")


def show_average():
    total = 0
    for i in range(3):
        grade = int(input("Grade: "))
        total = total + grade
    print("Average:", total / 3)


def main_report():
    show_header()
    show_average()


# show_title()
# welcome()
# welcome()
# welcome()
# main_menu()
main_report()
