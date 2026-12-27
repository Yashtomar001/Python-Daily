# dicts6_counting_dict.py

# 6. Counting with a dict (very common pattern)
words = ["py", "js", "py"]       # items with repeats
count = {}                       # empty counter
for w in words:                  # one word at a time
    count[w] = count.get(w, 0) + 1  # old count (or 0) + 1
print(count)                     # Output: {'py': 2, 'js': 1}