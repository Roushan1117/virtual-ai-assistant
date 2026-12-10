
"""
game.py

Implements a number guessing game
for the Virtual AI Assistant.
"""

import random


def play_guessing_game(user_name):
    """Allow the user five attempts to guess a number."""

    minimum_number = 1
    maximum_number = 20
    maximum_attempts = 5

    secret_number = random.randint(
        minimum_number,
        maximum_number
    )

    print("\nAssistant: Let's play the number guessing game!")
    print(f"Assistant: Guess a number between {minimum_number} and {maximum_number}.")
    print(f"Assistant: You have {maximum_attempts} attempts, {user_name}!")

    for attempt in range(1, maximum_attempts + 1):

        try:
            guess = int(input(
                f"\n{user_name}, enter your guess "
                f"(Attempt {attempt}/{maximum_attempts}): "
            ))

            if guess < minimum_number or guess > maximum_number:
                print("Assistant: Enter a number between 1 and 20.")
                continue

            if guess == secret_number:
                print(f"Assistant: Congratulations, {user_name}! You won!")
                return

            elif guess < secret_number:
                print("Assistant: Try a higher number!")

            else:
                print("Assistant: Try a lower number!")

        except ValueError:
            print("Assistant: Please enter a valid whole number.")

    print(
        f"\nAssistant: Game over, {user_name}! "
        f"The correct number was {secret_number}."
    )
