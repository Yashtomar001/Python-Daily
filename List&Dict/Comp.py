# 1. Old way first: empty list + loop + append
marks = [45, 82, 67, 90, 38]     # sample marks
passed_old = []                  # start empty
for m in marks:                  # one mark at a time
    if m >= 50:                  # keep only passing marks
        passed_old.append(m)     # add to the new list
print("Old way:", passed_old)    # Output: Old way: [82, 67, 90]

# 2. List comprehension: same thing in ONE line
passed = [m for m in marks if m >= 50]  # filter: keep m if m >= 50
doubled = [m * 2 for m in marks]        # transform: double every mark
print("Passed marks:", passed)   # Output: Passed marks: [82, 67, 90]
print("Doubled:", doubled)       # Output: Doubled: [90, 164, 134, 180, 76]

# 3. Transforming text items
names = ["yash", "rahul", "priya"]  # small-letter names
loud_names = [name.upper() for name in names]  # make each one capital
print("Names:", loud_names)      # Output: Names: ['YASH', 'RAHUL', 'PRIYA']

# 4. With range(): squares, and only even squares
squares = [n * n for n in range(1, 6)]  # squares of 1 to 5
even_squares = [n * n for n in range(1, 11) if n % 2 == 0]  # filter + transform
print("Squares:", squares)       # Output: Squares: [1, 4, 9, 16, 25]
print("Even squares:", even_squares)  # Output: Even squares: [4, 16, 36, 64, 100]

# 5. Dict comprehension: key: value in one line
marks_by_name = {"Yash": 82, "Rahul": 45, "Priya": 90}  # name -> marks
result = {name: ("Pass" if m >= 50 else "Retry")  # store in result
          for name, m in marks_by_name.items()}  # decide per student
print("Result:", result)                    # show output
# Output: Result: {'Yash': 'Pass', 'Rahul': 'Retry', 'Priya': 'Pass'}

# 6. Set comprehension: unique values only
letters = {ch for ch in "banana"}  # set keeps each letter once
print("Unique letters:", sorted(letters))  # Output: Unique letters: ['a', 'b', 'n']