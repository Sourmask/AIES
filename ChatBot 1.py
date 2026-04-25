import random
import re

KB = {

    r'hello|hi|hey': ["Hello!", "Hi there!"],

    r'ai': ["AI means Artificial Intelligence."],

    r'machine learning': ["ML is a part of AI."],

    r'name|who are you': ["I'm a chatbot."],

    r'bye|exit': ["Goodbye!"]

}

def chatbot(user_input):
    user_input = user_input.lower().strip()

    for key, responses in KB.items():
        if re.search(key, user_input):
            return random.choice(responses)

    return random.choice([
        "I didn't get that.",
        "Can you rephrase?",
        "Not sure about that."
    ])

# Run chatbot
print("=== Chatbot ===")
while True:
    user = input("You: ")

    if "exit" in user.lower():
        print("Bot: Bye!")
        break

    print("Bot:", chatbot(user))