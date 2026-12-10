
def get_user_name():
    while True:
        name = input("Assistant: Hello! What is your name? ").strip()
        if name:
            return name.title()
        print("Assistant: Please enter a valid name.")

def build_greeting(name):
    return (f"Assistant: Nice to meet you, {name}!"
            "I'm Mini Alexa, your virtual assistant.")

def personalized_response(name,message):
    return f"{name}: {message}!"