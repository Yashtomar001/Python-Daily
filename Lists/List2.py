# Difference between append(), insert(), and extend()

# 1. append(): Adds ONE item at the end (even if it's a list)
a = [1, 2]
a.append([3, 4])
print("append:", a)       # [1, 2, [3, 4]]

# 2. extend(): Unpacks and adds EACH item at the end
b = [1, 2]
b.extend([3, 4])
print("extend:", b)       # [1, 2, 3, 4]

# 3. insert(): Adds an item at a SPECIFIC index
c = [1, 2]
c.insert(1, 99)
print("insert:", c)       # [1, 99, 2]
