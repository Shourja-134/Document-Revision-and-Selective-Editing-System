# Number Guessing Game Code

import random

# Assigning a random value between 1-100
n = random.randint(1, 100)
attempts = 0

while attempts < 5:
    try:
        # Taking guess input from user
        g = int(input("Enter guessing number between 1-100: "))
    except ValueError:
        print("Please enter a valid integer!")
        continue

    if g < 1 or g > 100:
        print("Guess must be between 1 and 100!")
        continue

    attempts += 1

    if n == g:
        print(f"Found Random Number: {g}")
        print("You Win!")
        break
    elif n > g:
        print("Too Low!")
    else:
        print("Too High!")
else:
    print("You Lose!")
    print("Random Number was", n)

print("Game Over!")