class BankAccount:
    def __init__(self, account_number, holder_name, initial_deposit=0.0):
        self.account_number = account_number
        self.holder_name = holder_name
        self._balance = float(initial_deposit)
        self._history = [f"Account opened with balance: {self._balance:.2f}"]

    def deposit(self, amount):
        if amount <= 0:
            return False, "Deposit amount must be greater than 0."
        self._balance += amount
        self._history.append(f"Deposited: +{amount:.2f} | Balance: {self._balance:.2f}")
        return True, f"Deposited {amount:.2f}. Current balance: {self._balance:.2f}"

    def withdraw(self, amount):
        if amount <= 0:
            return False, "Withdrawal amount must be greater than 0."
        if amount > self._balance:
            return False, "Insufficient balance."
        self._balance -= amount
        self._history.append(f"Withdrew: -{amount:.2f} | Balance: {self._balance:.2f}")
        return True, f"Withdrew {amount:.2f}. Current balance: {self._balance:.2f}"

    def get_balance(self):
        return self._balance

    def get_history(self):
        return list(self._history)

    def summary(self):
        return f"[{self.account_number}] {self.holder_name} | Balance: {self._balance:.2f}"


class BankSystem:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def create_account(self, account_number, holder_name, initial_deposit=0.0):
        key = account_number.strip().upper()
        if not key:
            return False, "Account number cannot be empty."
        if key in self.accounts:
            return False, f"Account '{key}' already exists."
        if initial_deposit < 0:
            return False, "Initial deposit cannot be negative."

        self.accounts[key] = BankAccount(key, holder_name, initial_deposit)
        return True, f"Account '{key}' created for {holder_name}."

    def get_account(self, account_number):
        return self.accounts.get(account_number.strip().upper())

    def list_accounts(self):
        return list(self.accounts.values())


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Amount must be greater than 0. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_non_negative_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Amount cannot be negative. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def show_bank_menu(bank_name):
    print(f"\n=== {bank_name} - Account Manager ===")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance & History")
    print("5. View All Accounts")
    print("6. Exit")


def run_bank_manager():
    bank = BankSystem("Python National Bank")

    while True:
        show_bank_menu(bank.bank_name)
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            acc_no = input("Enter Account Number: ").strip()
            holder = input("Enter Account Holder Name: ").strip()
            if not holder:
                print("Holder name cannot be empty.\n")
                continue

            initial = get_non_negative_float("Enter initial deposit (0 if none): ")
            created, message = bank.create_account(acc_no, holder, initial)
            print(f"{message}\n" if created else f"Error: {message}\n")

        elif choice == "2":
            acc_no = input("Enter Account Number: ").strip()
            account = bank.get_account(acc_no)
            if not account:
                print("Account not found.\n")
                continue

            amount = get_positive_float("Enter amount to deposit: ")
            ok, message = account.deposit(amount)
            print(f"{message}\n" if ok else f"Error: {message}\n")

        elif choice == "3":
            acc_no = input("Enter Account Number: ").strip()
            account = bank.get_account(acc_no)
            if not account:
                print("Account not found.\n")
                continue

            amount = get_positive_float("Enter amount to withdraw: ")
            ok, message = account.withdraw(amount)
            print(f"{message}\n" if ok else f"Error: {message}\n")

        elif choice == "4":
            acc_no = input("Enter Account Number: ").strip()
            account = bank.get_account(acc_no)
            if not account:
                print("Account not found.\n")
                continue

            print(f"\nAccount: {account.account_number} ({account.holder_name})")
            print(f"Current Balance: {account.get_balance():.2f}")
            print("Transaction History:")
            for item in account.get_history():
                print(f"  - {item}")

        elif choice == "5":
            accounts = bank.list_accounts()
            if not accounts:
                print("\nNo accounts created yet.")
            else:
                print("\n--- All Bank Accounts ---")
                for idx, acc in enumerate(accounts, start=1):
                    print(f"{idx}. {acc.summary()}")

        elif choice == "6":
            print("Exiting Bank Account Manager.")
            break

        else:
            print("Invalid choice! Please select 1 to 6.\n")


if __name__ == "__main__":
    run_bank_manager()
