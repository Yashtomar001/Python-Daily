# files1_writing_file.py

# 1. Writing a file ("w" = write, replaces old content)
with open("notes.txt", "w") as f:  # with = file closes by itself
    f.write("First note\n")        # \n moves to the next line
    f.write("Second note\n")       # second line in the file
print("File written")              # Output: File written