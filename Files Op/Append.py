# files2_appending.py

# Setup (runs alone)
with open("notes.txt", "w") as f:  # with = file closes by itself
    f.write("First note\n")        # \n moves to the next line
    f.write("Second note\n")       # second line in the file

# 2. Appending ("a" = add at the end, old content stays)
note = input("Write a note: ")     # user types: Revise loops
with open("notes.txt", "a") as f:  # open in append mode
    f.write(note + "\n")           # add the new note as a new line

# Try it
print(note)  # Output: values above