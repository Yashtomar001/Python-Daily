# oop2_making_objects_them.py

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

# 2. Making objects and using them
acc = BankAccount("Yash", 1000)  # object 1: Yash, starting Rs 1000
acc.deposit(500)                 # Output: Deposited 500. Balance: 1500
acc.withdraw(200)                # Output: Withdrew 200. Balance: 1300
acc.withdraw(5000)               # Output: Not enough balance!
print(acc)                       # Output: Yash's account: Rs 1300
print(acc.owner, acc.balance)    # Output: Yash 1300 (reading attributes)