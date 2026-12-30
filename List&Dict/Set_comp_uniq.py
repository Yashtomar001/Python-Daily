# day11_list_dict6_set_comprehension_unique.py

# 6. Set comprehension: unique values only
letters = {ch for ch in "banana"}  # set keeps each letter once
print("Unique letters:", sorted(letters))  # Output: Unique letters: ['a', 'b', 'n']