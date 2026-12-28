# files5_error_handling_try.py

# 5. Error handling: try / except / else / finally
try:                               # risky code goes here
    number = int(input("Enter a number: "))  # user types: abc
    print("You entered:", number)  # runs only if conversion worked
except ValueError:                 # letters instead of a number
    print("That was not a number!")  # Output: That was not a number!
else:                              # runs only when there was NO error
    print("No error, well done")            # show output
finally:                           # always runs, error or not
    print("Program finished")      # Output: Program finished