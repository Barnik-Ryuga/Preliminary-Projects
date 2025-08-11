import random

num = random.randint(1, 100)

m = int(input("Enter the number you have to guess: "))
while(True):
    if m==num:
        print("Well done! You guessed the number!")
        break
    elif m < num:
        print("The number is higher than your guess.")
        m= int(input("Enter the number you have to guess: "))
    else:
        print("The number is lower than your guess.")
        m = int(input("Enter the number you have to guess: "))