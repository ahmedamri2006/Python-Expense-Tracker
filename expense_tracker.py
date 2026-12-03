expenses = []

def add_expense():
    description = input("Description: ")

    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid amount.")
        return

    expenses.append({
        "description": description,
        "amount": amount
    })

    print("Expense added!")


def show_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n===== EXPENSE LIST =====")

    for number, expense in enumerate(expenses, start=1):
        print(f"{number}. {expense['description']} - "
              f"{expense['amount']:.2f}")


def show_total():
    total = sum(item["amount"] for item in expenses)
    print(f"Total: {total:.2f}")


def delete_expense():
    if not expenses:
        print("No expenses to delete.")
        return

    show_expenses()

    try:
        number = int(input("Enter the expense number to delete: "))
        if number < 1 or number > len(expenses):
            print("Invalid expense number.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    removed = expenses.pop(number - 1)
    print(f"Deleted expense: {removed['description']}")


def show_average():
    if not expenses:
        print("No expenses recorded.")
        return

    average = sum(item["amount"] for item in expenses) / len(expenses)
    print(f"Average expense: {average:.2f}")


def main():
    while True:
        print("\n===== SMART PERSONAL EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")

        choice = input("Your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            show_expenses()

        elif choice == "3":
            show_total()

        elif choice == "4":
            print("Goodbye!")
            break

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            show_average()

        else:
            print("Invalid choice. Please choose between 1 and 6.")


if __name__ == "__main__":
    main()
