"""
Lumi - Rule-Based AI Chatbot
DecodeLabs Project 1
"""

RESPONSES = {

    "hello": "Hello! Welcome to Lumi. How can I help you?",

    "hi": "Hi there! What would you like to know?",

    "hey": "Hey! Nice to meet you.",

    "how are you":
        "I'm doing great! I'm always ready to chat.",

    "what is your name":
        "I'm Lumi, a Rule-Based AI Chatbot built for DecodeLabs Project 1.",

    "who are you":
        "I'm Lumi! I use predefined rules and a Python dictionary to respond to your messages.",

    "what is python":
        "Python is a high-level programming language known for its simplicity and readability.",

    "what is ai":
        "Artificial Intelligence is the field of creating systems that can perform tasks that normally require human intelligence.",

    "what is machine learning":
        "Machine Learning is a branch of AI where computers learn patterns from data instead of being explicitly programmed for every task.",

    "thanks":
        "You're welcome!",

    "thank you":
        "You're welcome!",

    "help":
        "I can answer basic questions about myself, Python, AI, and Machine Learning."
}


def run_chatbot():

    print("=" * 50)
    print("LUMI - RULE-BASED AI CHATBOT")
    print("=" * 50)
    print("Type 'help' to see available questions.")
    print("Type 'exit', 'bye', or 'quit' to stop.")
    print("=" * 50)

    while True:

        raw_input = input("You: ")

        clean_input = raw_input.lower().strip()

        if clean_input in ["exit", "bye", "quit"]:

            print("Lumi: Goodbye! Thanks for chatting.")
            break

        reply = RESPONSES.get(
            clean_input,
            "I'm sorry, I don't understand that yet. Try typing 'help'."
        )

        print(f"Lumi: {reply}")


if __name__ == "__main__":
    run_chatbot()