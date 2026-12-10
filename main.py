
"""
main.py

Virtual AI Assistant - Mini Alexa
Nexbridge Technologies AI Internship Project

Implemented Features:
Stage 2 - Greeting and User Memory
Stage 3 - Date, Time and Calculator
Stage 4 - Quotes, Jokes, Facts and Guessing Game
Stage 5 - Rule-Based Recommendation and Perceptron
Stage 6 - Complete Assistant Integration
"""

# Import help menu
from help_menu import display_help

# Import greeting functions
from greetings import (
    get_user_name,
    build_greeting,
    personalized_response
)

# Import date and time functions
from datetime_utils import (
    get_current_date,
    get_current_time
)

# Import calculator functions
from calculator import (
    parse_expression,
    calculate
)

# Import entertainment functions
from content import (
    get_random_quote,
    get_random_joke,
    get_random_fact
)

# Import number guessing game
from game import play_guessing_game

# Import AI concept demonstrations
from ai_concepts import (
    recommend_activity,
    perceptron_demo
)


def main():
    """Main function controlling the Virtual AI Assistant."""

    # Application header
    print("\n" + "=" * 55)
    print("          MINI ALEXA - VIRTUAL AI ASSISTANT")
    print("=" * 55)

    # Capture user's name
    user_name = get_user_name()

    # Personalized greeting
    print("\nAssistant: " + build_greeting(user_name))

    print("\nAssistant: Type 'help' to explore my features.")
    print("Assistant: Type 'exit' to close the assistant.")

    # Main command-processing loop
    while True:

        try:
            command = input(f"\n{user_name}: ").strip().lower()

            if not command:
                print("Assistant: Please enter a command.")
                continue

            # 1. Exit
            if command in ["exit", "quit", "bye"]:

                print(
                    "Assistant:",
                    personalized_response(user_name, "Goodbye")
                )

                print("Thank you for using Mini Alexa!")
                break

            # 2. Greeting
            elif command in ["hello", "hi", "hey"]:

                print(
                    "Assistant:",
                    personalized_response(user_name, "Hello")
                )

            # 3. Assistant status
            elif command == "how are you":

                print(
                    "Assistant:",
                    personalized_response(user_name, "I'm doing great")
                )

            # 4. Current date
            elif command in ["date", "today", "current date"]:

                current_date = get_current_date()

                print(
                    f"Assistant: Today's date is {current_date}, "
                    f"{user_name}!"
                )

            # 5. Current time
            elif command in ["time", "current time"]:

                current_time = get_current_time()

                print(
                    f"Assistant: The current time is {current_time}, "
                    f"{user_name}!"
                )

            # 6. Calculator
            elif command == "calculate" or command.startswith("calculate "):

                expression = command[len("calculate"):].strip()

                try:
                    num1, operator, num2 = parse_expression(expression)

                    result = calculate(num1, operator, num2)

                    print(
                        f"Assistant: The result is {result:g}, "
                        f"{user_name}!"
                    )

                except ZeroDivisionError:
                    print("Assistant: Division by zero is not allowed.")

                except ValueError as error:
                    print(f"Assistant: {error}")

            # 7. Motivational quote
            elif command in ["quote", "motivation", "motivational quote"]:

                print(
                    f"\nAssistant: Here's a motivational quote "
                    f"for you, {user_name}:"
                )

                print(f'"{get_random_quote()}"')

            # 8. Joke
            elif command in ["joke", "tell me a joke"]:

                print(
                    f"\nAssistant: Here's a joke for you, {user_name}:"
                )

                print(get_random_joke())

            # 9. Interesting fact
            elif command in ["fact", "tell me a fact"]:

                print(
                    f"\nAssistant: Here's an interesting fact, "
                    f"{user_name}:"
                )

                print(get_random_fact())

            # 10. Number guessing game
            elif command in ["game", "play game", "guessing game"]:

                play_guessing_game(user_name)

            # 11. Activity recommendation
            elif command in [
                "recommend",
                "recommend activity",
                "suggest activity"
            ]:

                recommendation = recommend_activity()

                print(f"\nAssistant: {recommendation}")

            # 12. Perceptron demonstration
            elif command in ["perceptron", "perceptron demo"]:

                perceptron_demo()

            # 13. Help menu
            elif command == "help":

                display_help()

            # 14. Unknown command
            else:

                print(
                    "Assistant:",
                    personalized_response(
                        user_name,
                        "I'm not sure I understood that. "
                        "Type 'help' to see available commands"
                    )
                )

        except (EOFError, KeyboardInterrupt):

            print("\nAssistant: Session interrupted.")

            print(
                "Assistant:",
                personalized_response(user_name, "Goodbye")
            )

            break


# Execute application
if __name__ == "__main__":
    main()
