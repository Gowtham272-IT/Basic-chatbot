# Basic Rule-Based Chatbot

def chatbot():

    print("==============================")
    print("       WELCOME TO CHATBOT")
    print("==============================")

    print("Hello! I am your Python Chatbot.")
    print("You can chat with me.")
    print("Type 'bye' to exit.\n")

    while True:

        user_input = input("You: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Bot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks! How about you?")

        elif user_input == "what is your name":
            print("Bot: I am a Python Chatbot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python programming.")

        elif user_input == "good morning":
            print("Bot: Good morning! Have a nice day.")

        elif user_input == "thank you":
            print("Bot: You're welcome!")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a great day!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Start chatbot
chatbot()