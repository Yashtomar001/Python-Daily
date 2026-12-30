# day11_list_dict2_list_comprehension_same.py

# Setup (runs alone)
marks = [45, 82, 67, 90, 38]     # sample marks
passed_old = []                  # start empty
for m in marks:                  # one mark at a time
    if m >= 50:                  # keep only passing marks
        passed_old.append(m)     # add to the new list

# 2. List comprehension: same thing in ONE line
passed = [m for m in marks if m >= 50]  # filter: keep m if m >= 50
doubled = [m * 2 for m in marks]        # transform: double every mark
print("Passed marks:", passed)   # Output: Passed marks: [82, 67, 90]
print("Doubled:", doubled)       # Output: Doubled: [90, 164, 134, 180, 76]