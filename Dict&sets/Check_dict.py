# dicts4_checking_listing_keys.py

# Setup (runs alone)
student = {"name": "Yash", "age": 19, "city": "Delhi"}  # labelled data
contacts = {"Yash": "9999999999", "Rahul": "8888888888"} # name -> phone
contacts["Priya"] = "7777777777" # add a new key
contacts["Rahul"] = "6666666666" # change an existing value
removed = contacts.pop("Priya")  # remove + return the value

# 4. Checking and listing keys / values
print("Yash" in contacts)        # Output: True (is this key present?)
print(list(student.keys()))      # Output: ['name', 'age', 'city']
print(list(student.values()))    # Output: ['Yash', 19, 'Delhi']
print(len(student))              # Output: 3 (number of pairs)