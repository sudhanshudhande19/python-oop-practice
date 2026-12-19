# Q02. Bank Account Using Encapsulation

# Create a BankAccount class.

# Steps:

    # Create account holder and private balance attributes.
    # Create a getter to display the balance.
    # Create a deposit method.
    # Create a withdrawal method.
    # Prevent negative deposits and withdrawals greater than the available balance.

# ------------------------------------------------------------------------------------------------------------------

class BankAccount:
    def __init__(self, holder, balance):
        self.holder = holder
        self.__balance = balance

    # Getter method
    def get_balance(self):
        return self.__balance

    # Deposit method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: ₹{amount}")
        else:
            print("Deposit amount must be positive!")

    # Withdrawal method
    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive!")
        elif amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            print(f"Withdrawn: ₹{amount}")


# Create object
account = BankAccount("Sudhanshu", 5000)

print("Account Holder:", account.holder)
print("Initial Balance:", account.get_balance())

account.deposit(2000)
account.withdraw(3000)
account.withdraw(10000)
account.deposit(-500)

print("Final Balance:", account.get_balance())



        