
"""
content.py

Stores motivational quotes, jokes, and facts
for the Virtual AI Assistant.
"""

import random


# Predefined motivational quotes
QUOTES = [
    "Believe in yourself and all that you are.",
    "Great things take time. Keep working hard.",
    "Success is the result of consistent effort.",
    "Every day is a new opportunity to improve.",
    "Do something today that your future self will thank you for."
]


# Predefined jokes
JOKES = [
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? It left its Windows open!",
    "Why did the developer go broke? Because they used up all their cache!",
    "What do you call a computer that sings? A-Dell!"
]


# Predefined interesting facts
FACTS = [
    "A day on Venus is longer than its year.",
    "The human brain contains approximately 86 billion neurons.",
    "Honey can remain edible for thousands of years when stored properly.",
    "Octopuses have three hearts.",
    "The Earth is not a perfect sphere; it is slightly flattened at the poles."
]


def get_random_quote():
    """Return a randomly selected motivational quote."""
    return random.choice(QUOTES)


def get_random_joke():
    """Return a randomly selected joke."""
    return random.choice(JOKES)


def get_random_fact():
    """Return a randomly selected interesting fact."""
    return random.choice(FACTS)
