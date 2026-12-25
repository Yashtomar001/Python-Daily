# Difference between .sort() vs sorted() and = vs .copy()

nums = [40, 10, 50, 20, 30]

# sorted(): Returns a NEW sorted list, original stays unchanged
new_nums = sorted(nums)
print("Original:", nums)             # [40, 10, 50, 20, 30]
print("sorted():", new_nums)         # [10, 20, 30, 40, 50]

# .sort(): Modifies the ORIGINAL list directly
nums.sort(reverse=True)
print("After .sort():", nums)        # [50, 40, 30, 20, 10]

# = vs .copy()
a = [1, 2, 3]
ref = a                              # Points to the SAME list
copy_a = a.copy()                    # Independent COPY

a.append(4)
print("Reference (=):", ref)         # [1, 2, 3, 4] (Affected)
print("Copy (.copy()):", copy_a)     # [1, 2, 3]    (Safe)
