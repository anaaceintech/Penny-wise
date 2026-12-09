from datetime import datetime
from expense_manager import (
    add_expense,
    calculate_total_expenses,
    calculate_category_totals,
    get_expenses_by_date,
    get_expenses_by_category,
    delete_expense,
    save_expenses,
    load_expenses,
    validate_amount,
    validate_date,
    validate_expense
)

def display_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['description']} - "
            f"₦{expense['amount']:.2f} - "
            f"{expense['category']} - {expense['date']}"
        )


def display_spending_summary(expenses):
    print("\n--- SPENDING SUMMARY ---")
    print(f"Total spent: ₦{calculate_total_expenses(expenses):.2f}")

    print("\nSpending by category:")
    for category, total in calculate_category_totals(expenses).items():
        print(f"{category}: ₦{total:.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n====== PENNYWISE ======")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View spending summary")
        print("4. Search by date")
        print("5. Search by category")
        print("6. Delete expense")
        print("7. Save and exit")

        choice = input("Choose an option: ")

        if choice == "1":
            description = input("Expense description: ")
            amount = input("Amount in naira: ")
            category = input("Category: ").strip()
            date = input("Date (YYYY-MM-DD): ").strip()

            if not validate_expense(description, amount, category):
               print("Invalid expense details. Check the description, amount and category.")
               continue

            if not validate_date(date):
               print("Invalid date. Use YYYY-MM-DD.")
               continue

            expenses.append(
                add_expense(description, float(amount), category, date)
            )
            print("Expense added successfully!")     

        elif choice == "2":
            display_expenses(expenses)

        elif choice == "3":
            display_spending_summary(expenses)

        elif choice == "4":
            date = input("Enter date (YYYY-MM-DD): ")
            display_expenses(get_expenses_by_date(expenses, date))

        elif choice == "5":
            category = input("Enter category: ")
            display_expenses(
                get_expenses_by_category(expenses, category)
            )

        elif choice == "6":
            display_expenses(expenses)

            try:
                index = int(input("Enter expense number to delete: ")) - 1
                updated_expenses = delete_expense(expenses, index)

                if len(updated_expenses) < len(expenses):
                    expenses = updated_expenses
                    print("Expense deleted.")
                else:
                    print("Invalid expense number.")

            except ValueError:
                print("Enter a valid number.")

        elif choice == "7":
            save_expenses(expenses)
            print("Expenses saved. Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()