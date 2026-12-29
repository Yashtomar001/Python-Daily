# oop1_class_blueprint_object.py

# 1. Class = blueprint, object = one real thing made from it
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

# Try it
print("BankAccount ready")  # Output: BankAccount ready