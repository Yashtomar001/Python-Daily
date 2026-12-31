# --- my_tools.py --- (your own module: functions to reuse)
def greet(name):                 # greeting function
    return f"Hello, {name}!"     # answer goes back to the caller

def square(number):              # square function
    return number * number       # number times itself

def cube(number):                # cube function
    return number ** 3           # number to the power 3


# --- day12_modules.py --- (the file you run)
import math                      # built-in maths toolbox
import random                    # built-in randomness toolbox
from datetime import date, timedelta  # take only these two tools

from Module import cube, greet, square  # your own functions

# 1. Your own module at work
print(greet("Yash"))             # Output: Hello, Yash!
print("Square of 9:", square(9)) # Output: Square of 9: 81
print("Cube of 4:", cube(4))     # Output: Cube of 4: 64

# 2. math module: roots, rounding, pi
print("Square root of 144:", math.sqrt(144))  # Output: Square root of 144: 12.0
print("Ceil of 4.2:", math.ceil(4.2))         # Output: Ceil of 4.2: 5
print("Pi:", round(math.pi, 2))               # Output: Pi: 3.14

# 3. random module: seed makes it repeatable for testing
random.seed(7)                   # fix the sequence
print("Lucky number:", random.randint(1, 10))  # Output: Lucky number: 6
print("Coin flip:", random.choice(["heads", "tails"]))  # Output: Coin flip: heads

# 4. datetime module: today and date maths
today = date.today()             # today's real date
print("Today:", today)           # Output: Today: 2026-12-25 (your date differs)
print("After 7 days:", today + timedelta(days=7))  # Output: date 7 days later