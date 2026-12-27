# dicts5_looping_through_dictionary.py

# Setup (runs alone)
contacts = {"Yash": "9999999999", "Rahul": "8888888888"} # name -> phone
contacts["Priya"] = "7777777777" # add a new key
contacts["Rahul"] = "6666666666" # change an existing value
removed = contacts.pop("Priya")  # remove + return the value

# 5. Looping through a dictionary
for name, number in contacts.items():  # key + value together
    print(f"{name}: {number}")   # Output: Yash: 9999999999 / Rahul: 6666666666