# day12_modules_imports1_own_module_at.py

# Setup (runs alone)
def greet(name):                 # greeting function
    return f"Hello, {name}!"     # answer goes back to the caller
def square(number):              # square function
    return number * number       # number times itself
def cube(number):                # cube function
    return number ** 3           # number to the power 3
from my_tools import cube, greet, square  # your own functions

# 1. Your own module at work
print(greet("Yash"))             # Output: Hello, Yash!
print("Square of 9:", square(9)) # Output: Square of 9: 81
print("Cube of 4:", cube(4))     # Output: Cube of 4: 64
