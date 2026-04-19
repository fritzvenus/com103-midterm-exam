print("Expense Tracker Running...")
name = input("Student Name: ")
while True:
    budget_input = input("Weekly Budget: ")

    if budget_input.replace('.', '', 1).isdigit():
        budget = float(budget_input)
        break
    else:
        print("Invalid budget. Enter a number.")

categories = [
    "Food & Drinks",
    "Transportation",
    "Mobile / Internet",
    "School Supplies",
    "Entertainment"
]

print("\n====================================")
print("WEEKLY EXPENSE -- CATEGORIES")
print("====================================")
print("1. Food & Drinks   [Breakfast, Lunch, Snacks]")
print("2. Transportation  [Bus, Jeepney, Tricycle]")
print("3. Mobile / Internet [Load, Data plan, WiFi top-up]")
print("4. School Supplies [Notebooks, Pen, Books]")
print("5. Entertainment   [Movies, Sports, Hangout]")

expenses = []

for i in range(4):
    print("\n--- EXPENSE " + str(i+1) + " ---")

    while True:
        cat_input = input("Category (0 to skip): ")

        if cat_input.isdigit():
            cat = int(cat_input)
            if 0 <= cat <= 5:
                break
            else:
                print("Invalid choice. Enter 0–5 only.")
        else:
            print("Invalid input. Enter a number.")

    if cat == 0:
        continue

    description = input("Description: ")

    while True:
        amt_input = input("Amount: ")

        if amt_input.replace('.', '', 1).isdigit():
            amount = float(amt_input)
            break
        else:
            print("Invalid amount. Enter a number.")

    tag = ""
    if amount > 0.25 * budget:
        tag = "! High Expense Alert!"

    expenses.append([categories[cat - 1], description, amount, tag])

total = 0
for e in expenses:
    total += e[2]

remaining = budget - total

if remaining >= 0:
    status = "Budget OK! Keep it up."
else:
    status = "Overspent! Reduce spending."

print("\n====================================")
print(name.upper(), "-- WEEKLY EXPENSE LOG")
print("====================================")

print("Weekly Budget : P" + format(budget, ".2f"))

for i in range(len(expenses)):
    e = expenses[i]
    print("[" + str(i+1) + "] " + e[0])
    print("   " + e[1] + " - P" + format(e[2], ".2f") + " " + e[3])

print("------------------------------------")
print("Total Spent   : P" + format(total, ".2f"))
print("Remaining     : P" + format(remaining, ".2f"))
print("Status        : " + status)
print("====================================")

threshold = budget * 0.25
print("\n25% threshold: 25% of P" + str(int(budget)) +
      " = P" + format(threshold, ".2f"))