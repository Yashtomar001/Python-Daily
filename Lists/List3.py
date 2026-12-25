# Difference between remove(), pop(), del, and clear()

items = ["a", "b", "c", "d", "e"]

# 1. remove(): Deletes by VALUE (first match only)
items.remove("b")
print("After remove:", items)        # ['a', 'c', 'd', 'e']

# 2. pop(): Deletes by INDEX and RETURNS the removed item
popped = items.pop(1)
print("Popped item:", popped)        # 'c'
print("After pop:", items)           # ['a', 'd', 'e']

# 3. del: Deletes by index or slice (returns nothing)
del items[0]
print("After del:", items)           # ['d', 'e']

# 4. clear(): Removes ALL items
items.clear()
print("After clear:", items)         # []
