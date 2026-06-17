responses = {
    "hello": "Hey there! I am your AI assistant. How can I help you today?",
    "hi": "Hey there! I am your AI assistant. How can I help you today?",
    "hey": "Hey there! I am your AI assistant. How can I help you today?",
    "how are you": "I am doing great, thanks for asking! Ready to assist you.",
    "what is ai": "AI stands for Artificial Intelligence. It is the ability of a machine to think and learn like a human.",
    "what is machine learning": "Machine Learning is a type of AI where computers learn from data to make decisions without being explicitly programmed.",
    "what is python": "Python is a popular programming language known for its simple and readable syntax. It is widely used in AI and data science.",
    "who made you": "I was built by an AI engineering intern at DecodeLabs as part of Project 1.",
    "what can you do": "I can answer basic questions about AI, Machine Learning, and Python. Try asking me something!",
    "thanks": "You are welcome! Feel free to ask me anything.",
    "thank you": "You are welcome! Feel free to ask me anything.",
    "bye": "Goodbye! It was great talking to you. See you next time!",
    "help": "You can ask me about AI, Machine Learning, or Python. Type 'exit' anytime to quit.",
    "what is deep learning": "Deep Learning is a subset of Machine Learning that uses neural networks with many layers to learn from large amounts of data.",
    "what is a chatbot": "A chatbot is a program that simulates conversation with humans. You are talking to one right now!",
}


print(" Welcome to the DecodeLabs AI Chatbot")

print("Type 'help' to see what I can do.")
print("Type 'exit' to quit.\n")

while True:
    raw_input_text = input("You: ")
    clean_input = raw_input_text.lower().strip()

    if clean_input == "exit" or clean_input == "quit":
        print("Bot: Session ended. Goodbye!")
        break

    if clean_input == "":
        print("Bot: Please type something so I can help you.")
        continue

    reply = responses.get(clean_input, "I am not sure about that yet. Try asking about AI, Machine Learning, or Python!")
    print("Bot:", reply)
    print()