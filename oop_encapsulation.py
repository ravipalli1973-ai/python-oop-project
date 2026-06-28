class Bank:
    def __init__(self):
        self.__balance = 1000   # private variable

    def deposit(self, amount):
        self.__balance += amount

    def show_balance(self):
        print("Balance:", self.__balance)


# main program
b = Bank()
b.deposit(500)
b.show_balance()