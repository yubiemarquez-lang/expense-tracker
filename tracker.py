# Project: Expense Tracker - Installment 7
# Author: Aubren Katriel P. Marquez
# Description: Tracks expenses with input cleaning, CSV saving/loading, and error handling.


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
    print(f"Made by: {name}  |  Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax amount."""
    return subtotal * (tax_percent / 100.0)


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


def load_expenses():
    """Load saved expenses from expenses.csv and return them as a list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                clean_line = line.strip()
                if clean_line == "":
                    continue
                parts = clean_line.split(",")
                expenses.append({
                    "item": parts[0].strip().replace(",", ""),
                    "amount": float(parts[1].strip()),
                    "category": parts[2].strip().lower()
                })
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite expenses.csv with all current expenses."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    """Ask for a new expense, add it to the list, save it, and print its size message."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({
        "item": item,
        "amount": amount,
        "category": category
    })
    save_expenses(expenses)
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every stored expense numbered, or a message if none exist."""
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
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
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"Grand total:\t${grand_total:.2f}")

    if grand_total > budget:
        print(f"Over budget by ${grand_total - budget:.2f}!")
    elif grand_total > budget * 0.9:
        print(f"Careful: only ${budget - grand_total:.2f} left.")
    else:
        print(f"Within budget. ${budget - grand_total:.2f} left.")


def main():
    """Run the expense tracker application."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()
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