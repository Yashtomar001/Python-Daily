for i in range (1,11):
    print(f"7 x {i} = {7*i}")

#Number guessing game 
secret = 7
guess = 0
while guess != secret:
    guess = int(input("Guess a number (1-10) :"))
print("Correct ! You got it. ")