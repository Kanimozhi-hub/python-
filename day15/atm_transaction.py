
class InsufficientBalanceError(Exception):
    def __init__(self, message="Insufficient balance for this transaction."):
        super().__init__(message)


class BankAccount:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance

    # Method to check balance
    def check_balance(self):
        print(f" Current Balance: ₹{self.balance:.2f}")

    # Method to deposit money
    def deposit(self, amount):
        try:
            if not isinstance(amount, (int, float)):
                raise ValueError("Deposit amount must be a number.")
            if amount <= 0:
                raise ValueError("Deposit amount must be positive.")
            self.balance += amount
            print(f" ₹{amount:.2f} deposited successfully.")
            self.check_balance()
        except ValueError as e:
            print("", e)

    # Method to withdraw money
    def withdraw(self, amount):
        try:
            if not isinstance(amount, (int, float)):
                raise ValueError("Withdrawal amount must be a number.")
            if amount <= 0:
                raise ValueError("Withdrawal amount must be positive.")
            if amount > self.balance:
                raise InsufficientBalanceError()
            self.balance -= amount
            print(f" ₹{amount:.2f} withdrawn successfully.")
            self.check_balance()
        except ValueError as e:
            print("", e)
        except InsufficientBalanceError as e:
            print("", e)


def main():
    print("=====  ATM TRANSACTION SYSTEM =====")
    account = BankAccount(initial_balance=5000)  # Starting balance

    while True:
        print("\n1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        try:
            if choice == '1':
                account.check_balance()

            elif choice == '2':
                amount = float(input("Enter deposit amount: ₹"))
                account.deposit(amount)

            elif choice == '3':
                amount = float(input("Enter withdrawal amount: ₹"))
                account.withdraw(amount)

            elif choice == '4':
                print("Thank you for using the ATM. Have a nice day!")
                break

            else:
                raise ValueError("Invalid menu option. Please choose 1–4.")

        except ValueError as e:
            print("", e)

# Run the program
if __name__ == "__main__":
    main()
