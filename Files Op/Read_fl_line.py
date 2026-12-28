# files4_reading_line_by.py

# Setup (runs alone)
with open("notes.txt", "w") as f:  # with = file closes by itself
    f.write("First note\n")        # \n moves to the next line
    f.write("Second note\n")       # second line in the file
note = "Revise loops"  # sample value
with open("notes.txt", "a") as f:  # open in append mode
    f.write(note + "\n")           # add the new note as a new line
with open("notes.txt", "r") as f:  # open in read mode
    print(f.read())                # Output: First note / Second note / Revise loops

# 4. Reading line by line (best for big files)
with open("notes.txt", "r") as f:  # open again for line reading
    for line in f:                 # one line at a time
        print("-", line.strip())   # Output: - First note / - Second note / - Revise loops
