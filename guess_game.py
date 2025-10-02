# file: guess_game.py
import random

def play():
    name = input("What's your name? ")
    print(f"Hello {name}! I'm thinking of a number between 1 and 100.")
    secret = random.randint(1, 100)
    attempts = 0
    while True:
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue
        attempts += 1
        if guess == secret:
            print(f"Congrats {name}! You guessed it in {attempts} tries.")
            break
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

if __name__ == "__main__":
    play()
