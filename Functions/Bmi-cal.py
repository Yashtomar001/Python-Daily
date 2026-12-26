# functions6_real_bmi_calculator.py

# 6. Real use: BMI calculator with functions
def calculate_bmi(weight_kg, height_m):  # inputs: weight and height
    return weight_kg / (height_m ** 2)   # the BMI formula
def bmi_category(bmi):           # decides the category from the BMI
    if bmi < 18.5:               # too low
        return "Underweight"                # return answer
    if bmi < 25:                 # healthy range
        return "Normal"                     # return answer
    if bmi < 30:                 # high range
        return "Overweight"                 # return answer
    return "Obese"               # everything else
weight = float(input("Weight in kg: "))    # user types: 70
height_cm = float(input("Height in cm: ")) # user types: 175
bmi = calculate_bmi(weight, height_cm / 100)  # cm -> metres, then calculate
print(f"Your BMI is {bmi:.1f} ({bmi_category(bmi)})")  # Output: Your BMI is 22.9 (Normal)