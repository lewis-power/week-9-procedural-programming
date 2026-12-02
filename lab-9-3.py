# Lab 9 - Exercise 3
# Class BankAccount with name and balance, and methods to deposit, withdraw, check balance and display info of the account.

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: £{amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: £{amount}")
        elif amount > self.balance:
            print("Insufficient funds for withdrawal.")
        else:
            print("Withdrawal amount must be positive.")

    def check_balance(self):
        return self.balance

    def display_info(self):
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: £{self.balance}")

# Example to test the BankAccount class
account_1 = BankAccount("Bob", 1000)

def login():
    print("Welcome to your banking system!")
    print("Please enter your account name to login: ")
    while True:
        name = input("Account Name: ")
        if name == account_1.name:
            print(f"Welcome, {name}!")
            break
        else:
            print("Invalid account name. Please try again.")

def main():
    login()
    while True:
        print("Please choose an option:")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            print(f"Current Balance: £{account_1.check_balance()}")
        elif choice == '2':
            amount = float(input("Enter amount to deposit: "))
            account_1.deposit(amount)
        elif choice == '3':
            amount = float(input("Enter amount to withdraw: "))
            account_1.withdraw(amount)
        elif choice == '4':
            print(f"Thank you for using the banking system, {account_1.name}. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

main()
