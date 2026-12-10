
"""
help_menu.py

Displays all available commands.
"""


def display_help():

    print("\n" + "=" * 55)
    print("             MINI ALEXA - HELP MENU")
    print("=" * 55)

    commands = {
        "hello": "Greet the assistant",
        "how are you": "Check assistant status",
        "date": "Display current date",
        "time": "Display current time",
        "calculate 12 + 8": "Perform calculations",
        "quote": "Get a motivational quote",
        "joke": "Get a random joke",
        "fact": "Get an interesting fact",
        "game": "Play number guessing game",
        "recommend": "Get activity recommendation",
        "perceptron": "Demonstrate a perceptron",
        "help": "Display available commands",
        "exit": "Close the assistant"
    }

    for command, description in commands.items():
        print(f"{command:<22} - {description}")

    print("=" * 55)
