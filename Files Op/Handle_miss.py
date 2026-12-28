# files6_handling_missing_file.py

# 6. Handling a missing file safely
try:                               # this file does not exist
    open("missing.txt", "r")       # this line raises an error
except FileNotFoundError:          # catch that exact error
    print("File not found - check the name")  # Output: File not found - check the name