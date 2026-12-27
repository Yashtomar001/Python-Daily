# dicts8_sets_unique_items.py

# 8. Sets - unique items only (duplicates removed)
nums = [1, 2, 2, 3, 3, 3, 4]     # list with duplicates
unique = set(nums)               # set keeps each value once
print(sorted(unique))            # Output: [1, 2, 3, 4]
a = {1, 2, 3}                    # set A
b = {3, 4, 5}                    # set B
print(sorted(a & b))             # Output: [3] (common in both)
print(sorted(a | b))             # Output: [1, 2, 3, 4, 5] (everything together)
print(sorted(a - b))             # Output: [1, 2] (in A but not in B)