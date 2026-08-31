import re
import random
from datetime import datetime


# Predefined responses
responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hi! Nice to meet you.",
        "Hey! What can I do for you?"
    ],

    "how_are_you": [
        "I'm doing great! Thanks for asking.",
        "I'm fine and ready to chat!",
        "I'm good! How are you?"
    ],

    "name": [
        "My name is RuleBot.",
        "You can call me RuleBot!"
    ],

    "thanks": [
        "You're welcome!",
        "No problem!",
        "Happy to help!"
    ],

    "goodbye": [
        "Goodbye! Have a great day!",
        "Bye! See you later!",
        "Take care!"
    ]
}


# Function to clean the user's input
def normalize(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)
    return text.strip()


# Function to generate chatbot response
def get_response(user_input):

    text = normalize(user_input)

    # Greeting
    if re.search(r"\b(hi|hello|hey)\b", text):
        return random.choice(responses["greeting"])

    # How are you?
    elif re.search(r"\b(how are you|how are u|how r you)\b", text):
        return random.choice(responses["how_are_you"])

    # Name
    elif re.search(r"\b(your name|who are you|what is your name)\b", text):
        return random.choice(responses["name"])

    # Help
    elif re.search(r"\b(help|what can you do)\b", text):
        return (
            "I can respond to greetings, tell you my name, "
            "give the current date and time, and say goodbye."
        )

    # Time
    elif re.search(r"\b(time|current time)\b", text):
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    # Date
    elif re.search(r"\b(date|today|todays date)\b", text):
        current_date = datetime.now().strftime("%d %B %Y")
        return f"Today's date is {current_date}."

    # Thanks
    elif re.search(r"\b(thanks|thank you|thankyou)\b", text):
        return random.choice(responses["thanks"])

    # Goodbye
    elif re.search(r"\b(bye|goodbye|exit|quit)\b", text):
        return random.choice(responses["goodbye"])

    # Unknown input
    else:
        return (
            "Sorry, I don't understand that. "
            "Type 'help' to see what I can do."
        )


# Main chatbot function
def chat():

    print("=" * 50)
    print("       RULE-BASED AI CHATBOT")
    print("=" * 50)

    print("Type 'help' to see what I can do.")
    print("Type 'bye' to exit the chatbot.\n")

    while True:

        user_input = input("You: ")

        response = get_response(user_input)

        print("Bot:", response)

        # Stop chatbot
        if normalize(user_input) in ["bye", "goodbye", "exit", "quit"]:
            break


# Start chatbot
if __name__ == "__main__":
    chat()