# oop5_class_variable_vs.py

# 5. Class variable vs instance variable
class Student:                   # another small blueprint
    school = "ABC College"       # class variable: same for ALL students
    def __init__(self, name):    # constructor
        self.name = name         # instance variable: different per student

s1 = Student("Yash")             # student 1
s2 = Student("Rahul")            # student 2
print(s1.name, "-", s1.school)   # Output: Yash - ABC College
print(s2.name, "-", s2.school)   # Output: Rahul - ABC College