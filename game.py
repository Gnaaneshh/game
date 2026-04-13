import random

secret_number = random.randint(1, 10)
attempts = 3

print("Guess a number between 1 and 10")

while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("🎉 Correct! You win!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    attempts -= 1
    print("Attempts left:", attempts)

if attempts == 0:
    print("❌ Game Over! Number was", secret_number)