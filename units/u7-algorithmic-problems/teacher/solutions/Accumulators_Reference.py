# Unit 7.2 - reference solutions for the teacher.
# One function per task (define -> call, from Unit 1).
# Run ONE task at a time: remove the # from one call at the bottom.


# Warm-up: the accumulator starts once, before the loop
def fixed_warmup():
    total = 0
    for value in range(1, 6):
        total = total + value
    print("Total:", total)


# Guided example: total and average of 5 expenses (fixed number of rounds)
def expenses():
    total = 0
    count = 0
    for i in range(5):
        expense = int(input("Expense: "))
        total = total + expense
        count = count + 1
    print("Total:", total)
    print("Average:", total / count)


# Task 1: donations - fixed count, filter out 0/negative (2026-12-30: for exam scope, no while)
def donations():
    donors = 0
    total = 0
    for i in range(5):
        donation = int(input("Donation: "))
        if donation > 0:
            donors = donors + 1
            total = total + donation
    print("Donors:", donors)
    print("Total:", total)


# Task 1, original ministry version - a while loop that stops on 0 or a negative value
# Parked for post-exam use, once Unit 5.3 (while) is actually taught.
def donations_while():
    donors = 0
    total = 0
    donation = int(input("Donation: "))
    while donation > 0:
        donors = donors + 1
        total = total + donation
        donation = int(input("Donation: "))
    print("Donors:", donors)
    print("Total:", total)


# Shorthand: += is the same as total = total + value (recognition only)
def shorthand():
    total = 0
    count = 0
    for value in range(1, 6):
        total += value
        count += 1
    print("Total:", total, "Count:", count)


# Task 2: the lowest and the highest of 6 grades
def min_max():
    grade = int(input("Grade: "))
    minimum = grade
    maximum = grade
    for i in range(5):
        grade = int(input("Grade: "))
        if grade < minimum:
            minimum = grade
        if grade > maximum:
            maximum = grade
    print("Lowest:", minimum)
    print("Highest:", maximum)


# Task 3: 5 temperatures - average, coldest, hottest, and how many above 25
def temperatures():
    value = int(input("Temperature: "))
    total = value
    minimum = value
    maximum = value
    hot = 0
    if value > 25:
        hot = hot + 1
    for i in range(4):
        value = int(input("Temperature: "))
        total = total + value
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value
        if value > 25:
            hot = hot + 1
    print("Average:", total / 5)
    print("Coldest:", minimum)
    print("Hottest:", maximum)
    print("Above 25:", hot)


# fixed_warmup()
# expenses()
# donations()
# shorthand()
# min_max()
temperatures()
