def chatbot():
    print("Simple Chatbot")
    print("Type 'bye' to exit")

    while True:
        a = input("User: ").lower()

        if a == "hello":
            print("Bot: Hi!")
        elif a  == "how are you":
            print("Bot: I am fine, thanks!")
        elif a == "what is your name":
            print("Bot: My name is ChatBot.")
        elif a == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand.")

chatbot()