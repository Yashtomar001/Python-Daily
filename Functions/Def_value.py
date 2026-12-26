# functions3_default_value.py

# 3. Default value (used when the caller gives nothing)
def power(base, exp=2):          # exp is 2 if not given
    return base ** exp           # base to the power exp
print(power(5))                  # Output: 25 (5 squared, default used)
print(power(5, 3))               # Output: 125 (5 cubed, value given)