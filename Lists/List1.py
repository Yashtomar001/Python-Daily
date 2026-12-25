# Indexing vs Slicing

nums = [10, 20, 30, 40, 50]

# Indexing: Gets a single item
print("First item:", nums[0])        # 10
print("Last item:", nums[-1])        # 50

# Slicing: Gets a new sublist [start : stop : step]
print("Index 1 to 3:", nums[1:4])    # [20, 30, 40]
print("Every 2nd item:", nums[::2])  # [10, 30, 50]
print("Reversed list:", nums[::-1])  # [50, 40, 30, 20, 10]
