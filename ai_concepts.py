
"""
ai_concepts.py

Demonstrates basic AI concepts:
1. Rule-based activity recommendation
2. Simplified perceptron calculation
"""

from datetime import datetime


def recommend_activity():
    """
    Recommend an activity based on the current hour.
    This is a rule-based system, not machine learning.
    """

    current_hour = datetime.now().hour

    if 5 <= current_hour < 12:
        activity = "Good morning! Start your day with exercise or studying."

    elif 12 <= current_hour < 17:
        activity = "It's afternoon! Focus on learning or completing your tasks."

    elif 17 <= current_hour < 21:
        activity = "It's evening! Consider walking, relaxing, or pursuing a hobby."

    else:
        activity = "It's late! Relax and get enough sleep."

    return activity


def perceptron_demo():
    """
    Demonstrate a simplified perceptron using fixed weights and bias.
    No training is performed.
    """

    print("\nAssistant: SIMPLIFIED PERCEPTRON DEMONSTRATION")
    print("-" * 45)

    try:
        # Accept two numerical inputs
        input1 = float(input("Enter first input (0 or 1): "))
        input2 = float(input("Enter second input (0 or 1): "))

        if input1 not in [0, 1] or input2 not in [0, 1]:
            print("Assistant: Please enter only 0 or 1.")
            return

        # Fixed weights and bias
        weight1 = 0.5
        weight2 = 0.5
        bias = -0.7

        # Calculate weighted sum
        weighted_sum = (
            input1 * weight1
            + input2 * weight2
            + bias
        )

        # Step activation function
        if weighted_sum >= 0:
            output = 1
        else:
            output = 0

        # Display calculation
        print("\nAssistant: Perceptron Calculation")
        print(f"Input 1: {input1}")
        print(f"Input 2: {input2}")
        print(f"Weight 1: {weight1}")
        print(f"Weight 2: {weight2}")
        print(f"Bias: {bias}")
        print(f"Weighted Sum: {weighted_sum}")
        print(f"Final Output: {output}")

        print("\nAssistant: This is a simplified perceptron")
        print("demonstration using fixed weights.")

    except ValueError:
        print("Assistant: Please enter valid numerical inputs.")
