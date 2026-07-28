# Bank Account class

class BankAccount:
    def __init__(self, account_holder, starting_balance):
        self.account_holder = account_holder
        self.balance = starting_balance

    # Deposit money into the account
    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        self.balance += amount
        print(f"GHS {amount:.2f} deposited successfully.")

    # Withdraw money from the account
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if amount > self.balance:
            print("Transaction failed: Insufficient funds.")
            return

        self.balance -= amount
        print(f"GHS {amount:.2f} withdrawn successfully.")

    # Return current balance
    def get_balance(self):
        return self.balance

    # Display account details
    def _str_(self):
        return (
            f"Account[{self.account_holder}] | "
            f"Balance: GHS {self.balance:.2f}"
        )


# Demonstration

account1 = BankAccount("Daniella Koomson", 600)
account2 = BankAccount("Vera Nyavor", 3000)

# Transactions
account1.deposit(300)
account1.withdraw(400)
account2.withdraw(500)

print()
print(account1)
print(account2)

print("\nAttempting a failed withdrawal...")
account1.withdraw(1000)