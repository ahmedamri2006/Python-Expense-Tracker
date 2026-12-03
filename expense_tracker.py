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


def main():
    while True:
        print("\n===== SMART PERSONAL EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. Show expenses")
        print("3. Show total")
        print("4. Exit")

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

        else:
            print("Invalid choice. Please choose between 1 and 4.")


if __name__ == "__main__":
    main()
