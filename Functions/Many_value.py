# functions4_many_values_at.py

# 4. Many values at once: *args and **kwargs
def total(*nums):                # *args collects all numbers into a tuple
    return sum(nums)             # add them all
print(total(1, 2, 3, 4))         # Output: 10
def show(**info):                # **kwargs collects name=value pairs into a dict
    return info                  # give the dict back
print(show(name="Yash", age=19)) # Output: {'name': 'Yash', 'age': 19}