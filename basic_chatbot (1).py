

def get_response(user_input):
    user_input = user_input.lower().strip()

    greetings = ["hello", "hi", "hey"]
    wellbeing = ["how are you", "how are you doing", "how's it going"]
    farewells = ["bye", "goodbye", "see you"]
    thanks = ["thanks", "thank you"]
    name_questions = ["what is your name", "who are you"]

    if user_input in greetings:
        return "Hi! How can I help you today?"
    elif user_input in wellbeing:
        return "I'm fine, thanks! How about you?"
    elif user_input in farewells:
        return "Goodbye! Have a great day."
    elif user_input in thanks:
        return "You're welcome!"
    elif user_input in name_questions:
        return "I'm a simple chatbot built for the CodeAlpha internship."
    else:
        return "Sorry, I didn't understand that. Can you rephrase?"


def chat():
    print("=" * 40)
    print("       SIMPLE RULE-BASED CHATBOT")
    print("=" * 40)
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("Bot:", response)

        if user_input.lower().strip() in ["bye", "goodbye", "see you"]:
            break


if __name__ == "__main__":
    chat()
