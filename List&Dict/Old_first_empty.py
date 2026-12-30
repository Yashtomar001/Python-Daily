# day11_list_dict1_old_first_empty.py

# 1. Old way first: empty list + loop + append
marks = [45, 82, 67, 90, 38]     # sample marks
passed_old = []                  # start empty
for m in marks:                  # one mark at a time
    if m >= 50:                  # keep only passing marks
        passed_old.append(m)     # add to the new list
print("Old way:", passed_old)    # Output: Old way: [82, 67, 90]