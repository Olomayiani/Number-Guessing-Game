import random

# Guess number between 1 -100
number_to_guess = random.randint(1, 100)
# Loop
while True:
    try:
        # Generate random numbers
        guess = int(input("Guess the number (btwn 1 and 100) :"))
        if guess < number_to_guess:
            print("To low! Try again")
        elif guess > number_to_guess:
            print("To Hight! Try again")
        else:
            print("Congratulations You guess the number")
            break
    except ValueError:
        print("Please Input a valid number!")
