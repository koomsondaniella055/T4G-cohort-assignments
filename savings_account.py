from bank_account import BankAccount


class SavingsAccount(BankAccount):
    def __init__(self, account_holder, starting_balance, interest_rate):
        super().__init__(account_holder, starting_balance)
        self.interest_rate = interest_rate

    # Apply interest to the balance
    def apply_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.deposit(interest)

    # Display savings account details
    def __str__(self):
        return (
            f"SavingsAccount[{self.account_holder}] | "
            f"Balance: GHS {self.balance:.2f} | "
            f"Rate: {self.interest_rate}%"
        )


# Demonstration

savings = SavingsAccount("Daniella Koomson", 1000, 5)

savings.deposit(500)
savings.deposit(250)

print("\nApplying interest...")
savings.apply_interest()

print(savings)

print("\nMaking a withdrawal...")
savings.withdraw(300)

print(savings)