# Expense Tracker using File Handling

def add_expense():
    """Adds a new expense entry to expenses.txt."""
    category = input("Enter expense category: ").strip()
    amount = input("Enter amount: ").strip()
    date = input("Enter date (DD-MM-YYYY): ").strip()

    # Validate input
    if not category or not amount or not date:
        print("All fields are required!")
        return

    # Save expense details to file
    with open("expenses.txt", "a") as file:
        file.write(f"{category},{amount},{date}\n")

    print("Expense added successfully!")


def view_expenses():
    """Displays all expenses stored in the file."""
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        if not expenses:
            print("\nNo expenses recorded yet.")
            return

        print("\n------ All Expenses ------")
        print(f"{'Category':<15} {'Amount':<10} {'Date':<12}")
        print("-" * 40)
        for line in expenses:
            category, amount, date = line.strip().split(",")
            print(f"{category:<15} {amount:<10} {date:<12}")

    except FileNotFoundError:
        print("\nNo expenses found. Please add an expense first.")


def total_expenditure():
    """Calculates and displays the total amount spent."""
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        if not expenses:
            print("\nNo expenses recorded yet.")
            return

        total = 0
        for line in expenses:
            parts = line.strip().split(",")
            if len(parts) >= 2:
                try:
                    total += float(parts[1])
                except ValueError:
                    pass  # Skip invalid entries

        print(f"\nTotal Expenditure: ₹{total:.2f}")

    except FileNotFoundError:
        print("\nNo expenses found. Please add an expense first.")


# ---------- Main Program Loop ----------
while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Show Total Expenditure")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenditure()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
