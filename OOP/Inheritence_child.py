# oop4_inheritance_child_class.py

# Setup (runs alone)
class BankAccount:               # the blueprint
    def __init__(self, owner, balance=0):  # constructor: runs at creation
        self.owner = owner       # self = this particular object
        self.balance = balance   # each object keeps its own balance

    def deposit(self, amount):   # method = function inside a class
        self.balance += amount   # add money to THIS account
        print(f"Deposited {amount}. Balance: {self.balance}")  # show output

    def withdraw(self, amount):  # take money out, with a safety check
        if amount > self.balance:  # not enough money?
            print("Not enough balance!")    # show output
        else:                    # enough money, allow it
            self.balance -= amount          # update self.balance
            print(f"Withdrew {amount}. Balance: {self.balance}")  # show output

    def __str__(self):           # what print(object) should show
        return f"{self.owner}'s account: Rs {self.balance}"  # return answer

# 4. Inheritance: child class reuses the parent
class SavingsAccount(BankAccount):  # SavingsAccount IS a BankAccount
    def add_interest(self):      # one extra method of its own
        interest = self.balance * 0.04  # 4% interest
        self.balance += interest            # update self.balance
        print(f"Interest added. Balance: {self.balance}")  # show output

sav = SavingsAccount("Yash", 1000)  # uses the parent constructor
sav.deposit(500)                 # Output: Deposited 500. Balance: 1500 (parent method)
sav.add_interest()               # Output: Interest added. Balance: 1560.0 (own method)

# Try it
print(sav)  # Output: values above