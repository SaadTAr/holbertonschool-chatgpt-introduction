#!/usr/bin/python3


class Checkbook:
    """A simple checkbook that tracks a balance."""

    def __init__(self):
        """Start with a balance of 0."""
        self.balance = 0.0

    def deposit(self, amount):
        """Add amount to the balance and print the new balance."""
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        """Remove amount from the balance if there are enough funds."""
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        """Print the current balance."""
        print("Current Balance: ${:.2f}".format(self.balance))


def get_amount(prompt):
    """Ask for a positive number until the user enters a valid one."""
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Invalid amount. Please enter a number.")
            continue
        if amount <= 0:
            print("The amount must be greater than 0.")
            continue
        return amount


def main():
    cb = Checkbook()
    while True:
        action = input("What would you like to do? "
                       "(deposit, withdraw, balance, exit): ").strip().lower()
        if action == 'exit':
            break
        elif action == 'deposit':
            cb.deposit(get_amount("Enter the amount to deposit: $"))
        elif action == 'withdraw':
            cb.withdraw(get_amount("Enter the amount to withdraw: $"))
        elif action == 'balance':
            cb.get_balance()
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()
