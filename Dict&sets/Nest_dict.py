# dicts7_nested_dict_dict.py

# 7. Nested dict (dict inside dict) + dict comprehension
users = {"yash": {"age": 19, "city": "Delhi"}}  # dict inside a dict
print(users["yash"]["city"])     # Output: Delhi (two keys, one after another)
squares = {n: n * n for n in range(1, 5)}  # short-hand dict building
print(squares)                   # Output: {1: 1, 2: 4, 3: 9, 4: 16}