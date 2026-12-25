# Normal for loop vs List Comprehension

numbers = [1, 2, 3, 4, 5, 6]

# Method 1: Normal Loop
evens_loop = []
for n in numbers:
    if n % 2 == 0:
        evens_loop.append(n * 10)

# Method 2: List Comprehension (Cleaner & shorter)
evens_comp = [n * 10 for n in numbers if n % 2 == 0]

print("Loop result:", evens_loop)          # [20, 40, 60]
print("Comprehension result:", evens_comp) # [20, 40, 60]
