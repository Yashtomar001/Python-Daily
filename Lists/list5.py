# Difference between standard for loop vs enumerate()

tasks = ["Learn Python", "Commit on GitHub", "Revise Notes"]

# 1. Standard for loop: Gives ONLY values
print("--- Standard Loop ---")
for task in tasks:
    print(task)

# 2. enumerate(): Gives BOTH index and value
print("\n--- Enumerate Loop ---")
for index, task in enumerate(tasks, start=1):
    print(f"{index}. {task}")
