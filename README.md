# Mini Alexa – Virtual AI Assistant

## Project Overview

Mini Alexa is a beginner-friendly, text-based virtual assistant developed using Python as part of the Nexbridge Technologies AI Internship Program.

The application runs in the terminal and uses rule-based logic and Python's standard library to perform basic assistant tasks.

## Features

- Personalized greeting and session-based user name.
- Current date and time.
- Basic arithmetic calculator.
- Random motivational quotes.
- Random jokes and interesting facts.
- Number guessing game with limited attempts.
- Rule-based activity recommendations.
- Simplified perceptron demonstration.
- Interactive help menu.
- Graceful exit and error handling.

## Technologies Used

- Python
- Python Standard Library
- VS Code

## Project Structure

```text
Virtual-AI-Assistant/
│
├── main.py
├── greetings.py
├── datetime_utils.py
├── calculator.py
├── content.py
├── game.py
├── ai_concepts.py
├── help_menu.py
├── README.md
└── .gitignore
```

## Installation and Execution

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   `python -m venv .venv`

4. Activate it on Windows:

   `.venv\Scripts\Activate.ps1`

5. Run the application:

   `python main.py`

No external Python packages are required.

## Available Commands

| Command | Description |
|---|---|
| hello | Greet the assistant |
| how are you | Check assistant status |
| date | Display current date |
| time | Display current time |
| calculate 12 + 8 | Perform calculations |
| quote | Get a motivational quote |
| joke | Get a joke |
| fact | Get an interesting fact |
| game | Play number guessing game |
| recommend | Get activity recommendation |
| perceptron | Demonstrate a perceptron |
| help | Display available commands |
| exit | Close the assistant |

## AI Concepts Demonstrated

**Rule-Based System:** Recommends activities according to the current hour using predefined conditions.

**Perceptron:** Demonstrates weighted inputs, bias, weighted sum, and step activation using fixed values. It does not perform model training.

## Limitations

- Text-based terminal interface only.
- No speech recognition or voice output.
- No external APIs or cloud services.
- No persistent user memory.
- No trained machine-learning model.

## Learning Outcomes

- Python functions and modules.
- Conditional statements and loops.
- Exception handling.
- Standard library usage.
- Basic arithmetic and randomization.
- Rule-based decision-making.
- Introduction to perceptron calculations.

## Project Information

**Organization:** Nexbridge Technologies  
**Program:** AI Internship Program  
**Project:** Virtual AI Assistant (Mini Alexa)