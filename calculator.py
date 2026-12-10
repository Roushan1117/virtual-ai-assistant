
"""
calculator.py

Performs basic arithmetic operations
for the Virtual AI Assistant.
"""


def parse_expression(expression):
    """Extract two numbers and an arithmetic operator."""

    parts = expression.split()

    if len(parts) != 3:
        raise ValueError(
            "Please use this format: calculate 12 + 8"
        )

    try:
        num1 = float(parts[0])
        num2 = float(parts[2])

    except ValueError:
        raise ValueError(
            "Please enter valid numbers. Example: calculate 12 + 8"
        )

    operator = parts[1]

    if operator not in ["+", "-", "*", "/"]:
        raise ValueError(
            "Unsupported operator. Use +, -, * or /."
        )

    return num1, operator, num2


def calculate(num1, operator, num2):
    """Perform the requested arithmetic operation."""

    if operator == "+":
        return num1 + num2

    elif operator == "-":
        return num1 - num2

    elif operator == "*":
        return num1 * num2

    elif operator == "/":

        if num2 == 0:
            raise ZeroDivisionError(
                "Division by zero is not allowed."
            )

        return num1 / num2

    else:
        raise ValueError("Invalid arithmetic operator.")
