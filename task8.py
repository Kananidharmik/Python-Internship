def chatbot():
    print("Chatbot: Hello! I am a simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hi", "hello", "hey"]:
            print("Chatbot: Hello! How can I help you today?")
        elif "your name" in user_input:
            print("Chatbot: I am a simple rule-based chatbot.")
        elif "how are you" in user_input:
            print("Chatbot: I'm doing well, thank you for asking!")
        elif "weather" in user_input:
            print("Chatbot: Sorry, I cannot check weather right now.")
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a great day.")
            break
        else:
            print("Chatbot: I'm not sure how to respond to that.")

# Run chatbot
chatbot()
