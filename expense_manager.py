
import csv
from datetime import datetime


def add_expense(description, amount, category, date):
    expense = {
        "description": description,
        "amount": float(amount),
        "category": category,
        "date": date
    }
    return expense


def calculate_total_expenses(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

def categorize_expenses(expenses):
    categorized = {}

    for expense in expenses:
        category = expense["category"]

        if category not in categorized:
            categorized[category] = []

        categorized[category].append(expense)

    return categorized
def calculate_category_totals(expenses):
    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in totals:
            totals[category] = 0

        totals[category] += amount

    return totals


def get_expenses_by_date(expenses, date):
    return [
        expense for expense in expenses
        if expense["date"] == date
    ]


def get_expenses_by_category(expenses, category):
    return [
        expense for expense in expenses
        if expense["category"].lower() == category.lower()
    ]


def delete_expense(expenses, index):
    if 0 <= index < len(expenses):
        return expenses[:index] + expenses[index + 1:]

    return expenses.copy()


def save_expenses(expenses, filename="expenses.csv"):
    fieldnames = ["description", "amount", "category", "date"]

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)


def load_expenses(filename="expenses.csv"):
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)
            expenses = []

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

            return expenses

    except FileNotFoundError:
        return []

def main():
    from main import main as run_application
    run_application()


if __name__ == "__main__":
    main()

    
def validate_amount(amount):
    try:
        amount = float(amount)

        if amount <= 0:
            return False

        return True

    except ValueError:
        return False


def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True

    except ValueError:
        return False


def validate_expense(description, amount, category):
    return (
        bool(description.strip())
        and validate_amount(amount)
        and bool(category.strip())
    )