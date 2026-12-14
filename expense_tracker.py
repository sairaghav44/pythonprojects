import re
import math

print(f" Welcome to the Expense tracker :) ")
print("*" * 36)

# A list will hold one dictionary for each expense entered by the user.
expenses = []

while True:
    user_input = input("Enter 'Description : Amount' (or 'done') :")

    # Stop collecting entries when the user types done.
    if user_input.lower() == "done":
        break

    # split(':') separates the description from the amount.
    # strip() removes extra spaces around each part.
    parts = user_input.split(":")
    description = parts[0].strip()
    amount = float(parts[1].strip())

    # Store related details together as key-value pairs in a dictionary.
    expense = {
        "description": description,
        "amount": amount
    }

    expenses.append(expense)

    # Display the expenses collected so far.
    for expense in expenses:
        print(f"{expense['description']} : {expense['amount']}")

# Add the amount from every expense dictionary to get the total.
total = 0
for expense in expenses:
    total += expense["amount"]
print(f"Your total is: {total}")