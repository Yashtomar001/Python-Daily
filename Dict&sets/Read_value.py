# dicts2_reading_values.py

# Setup (runs alone)
student = {"name": "Yash", "age": 19, "city": "Delhi"}  # labelled data

# 2. Reading values (all ways)
print(student["name"])           # Output: Yash (direct key access)
print(student.get("age"))        # Output: 19 (.get is the safe way)
print(student.get("marks", "not added"))  # Output: not added (default if missing)