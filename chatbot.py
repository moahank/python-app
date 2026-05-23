import random

responses = {
    "hello": ["Hi there!", "Hello!", "Hey 👋"],
    "how are you": ["I'm doing great!", "All good here."],
    "bye": ["Goodbye!", "See you later!"]
}

print("Simple Python Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    found = False
    for key in responses:
        if key in user_input:
            print("Bot:", random.choice(responses[key]))
            found = True
            if key == "bye":
                exit()
            break

    if not found:
        print("Bot: I don't understand that yet.")