# Project: Expense Tracker - Installment 6
# Author: Aubren Katriel P. Marquez
# Description: Tracks expenses using functions, records, and a list.


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("            EXPENSE TRACKER")
    print("        Know where your money goes.")
    print("=" * 40)
    print()


def print_menu():
    """Print the main menu options."""
    print("\n1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Exit")


def print_footer(name):
    """Print the closing footer."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return a message describing the size of an expense."""
    if amount > 200:
        return "Huge expense are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for a new expense, append it to the list, and print its size message."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({
        "item": item,
        "amount": amount,
        "category": category
    })
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every stored expense numbered, or a message if none exist."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, subtotal, tax, grand total, and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax

    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t${tax}")
    print(f"Grand total:\t${grand_total}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget}!")
    elif grand_total > budget * 0.9:
        print(f"Careful: only ${budget - grand_total} left.")
    else:
        print(f"Within budget. ${budget - grand_total} left.")


def main():
    """Run the expense tracker application."""
    print_banner()
    expenses = []
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer("Aubren Katriel P. Marquez")
            break
        else:
            print("Please choose 1, 2, 3 or 4.")


main()