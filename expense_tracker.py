
import json
from datetime import datetime

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)          #converts into python list
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def get_next_id(expenses):
    if not expenses:
        return 1
    return max(expense["id"] for expense in expenses) + 1


def add_expense(expenses):
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")

    expense = {
        "id": get_next_id(expenses),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    save_expenses(expenses)

    print(f"Expense added successfully! ID = {expense['id']}")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\nExpenses:")
    for expense in expenses:
        print(
            f"ID: {expense['id']} | "
            f"Date: {expense['date']} | "
            f"Amount: ₹{expense['amount']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']}"
        )


def delete_expense(expenses):
    expense_id = int(input("Enter Expense ID to delete: "))

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expense deleted successfully!")
            return

    print("Expense ID not found.")


def total_expenses(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Expenses: ₹{total:.2f}")


def monthly_summary(expenses):
    summary = {}

    for expense in expenses:
        month = expense["date"][:7]  # YYYY-MM

        if month not in summary:
            summary[month] = 0

        summary[month] += expense["amount"]

    print("\nMonthly Summary:")
    for month, total in summary.items():
        print(f"{month} : ₹{total:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Show Total Expenses")
        print("5. Monthly Summary")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            delete_expense(expenses)

        elif choice == "4":
            total_expenses(expenses)

        elif choice == "5":
            monthly_summary(expenses)

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()