# dicts3_adding_changing_removing.py

# Setup (runs alone)
contacts = {"Yash": "9999999999", "Rahul": "8888888888"} # name -> phone

# 3. Adding, changing and removing
contacts["Priya"] = "7777777777" # add a new key
contacts["Rahul"] = "6666666666" # change an existing value
removed = contacts.pop("Priya")  # remove + return the value
print(contacts)                  # Output: {'Yash': '9999999999', 'Rahul': '6666666666'}
print("Removed:", removed)       # Output: Removed: 7777777777