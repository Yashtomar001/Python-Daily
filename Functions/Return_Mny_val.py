# functions5_returning_many_values.py

# 5. Returning many values together
def min_max(nums):               # one function, two answers
    return min(nums), max(nums)  # returns a tuple of 2 values
small, big = min_max([4, 9, 2])  # unpack the two answers
print(small, big)                # Output: 2 9