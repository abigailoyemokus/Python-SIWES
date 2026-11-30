class BankAccount:
    def __init__(self, account_name, balance):
        self.account_name = account_name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit successful.")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance.")

    def check_balance(self):
        print("Account Name:", self.account_name)
        print("Current Balance:", self.__balance)


account = BankAccount("Abigail", 50000)

account.deposit(10000)
account.withdraw(5000)
account.check_balance()