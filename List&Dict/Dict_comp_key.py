# day11_list_dict5_dict_comprehension_key.py

# Setup (runs alone)
marks = [45, 82, 67, 90, 38]     # sample marks
passed_old = []                  # start empty
for m in marks:                  # one mark at a time
    if m >= 50:                  # keep only passing marks
        passed_old.append(m)     # add to the new list

# 5. Dict comprehension: key: value in one line
marks_by_name = {"Yash": 82, "Rahul": 45, "Priya": 90}  # name -> marks
result = {name: ("Pass" if m >= 50 else "Retry")  # store in result
          for name, m in marks_by_name.items()}  # decide per student
print("Result:", result)                    # show output
# Output: Result: {'Yash': 'Pass', 'Rahul': 'Retry', 'Priya': 'Pass'}