# day12_modules_imports3_random_module_seed.py

# Setup (runs alone)
import random                    # built-in randomness toolbox

# 3. random module: seed makes it repeatable for testing
random.seed(7)                   # fix the sequence
print("Lucky number:", random.randint(1, 10))  # Output: Lucky number: 6
print("Coin flip:", random.choice(["heads", "tails"]))  # Output: Coin flip: heads