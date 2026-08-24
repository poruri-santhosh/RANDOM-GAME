import random

print("🎯 GUESS THE NUMBER GAME")
print("I'm thinking of a number between 1 and 100!")

number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < number:
            print("📈 Too low!")
        elif guess > number:
            print("📉 Too high!")
        else:
            print(f"🎉 Correct! You won in {attempts} attempts!")
            break
    except ValueError:
        print("❌ Please enter a valid number.")