for i in range (1,11):
    print(f"7 x {i} = {7*i}")

#Number guessing game 
secret = 7
guess = 0
while guess != secret:
    guess = int(input("Guess a number (1-10) :"))
print("Correct ! You got it. ")

# Loop control
for num in range(1, 6):
    if num == 2:
        continue  
    if num == 4:
        pass      
    if num == 5:
        break     
    print(num)    
    
# Nested loop
for i in range(1, 3):
    for j in range(1, 3):
        print(f"({i}, {j})")
