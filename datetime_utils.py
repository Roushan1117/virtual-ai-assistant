

from datetime import datetime


def get_current_date():
   
    current_date = datetime.now()

    formatted_date = current_date.strftime("%d %B %Y")

    return formatted_date


def get_current_time():
    """
    Return the current time in readable format.
    """

    current_time = datetime.now()

    formatted_time = current_time.strftime("%I:%M:%S %p")

    return formatted_time