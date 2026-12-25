"""
CodSoft AI Internship - Task 1
Rule-Based Chatbot
Run: python main.py
"""

import re
from datetime import datetime

def has(text: str, *phrases: str) -> bool:
    """Return True if any phrase appears as whole words in the text."""
    return any(re.search(rf"\b{re.escape(p)}\b", text) for p in phrases)


def is_exit(message: str) -> bool:
    return has(message.lower(), "bye", "goodbye", "exit", "quit")


def get_response(message: str) -> str:
    text = message.lower().strip()

    if is_exit(text):
        return "Goodbye! Have a great day."
    elif has(text, "your name", "who are you"):
        return "I am CodeBot, a simple rule-based chatbot."
    elif has(text, "how are you"):
        return "I'm doing well, thank you! How are you?"
    elif has(text, "help"):
        return "I can respond to greetings and questions about my name, the time and Python."
    elif has(text, "time"):
        return "The current time is " + datetime.now().strftime("%I:%M %p") + "."
    elif has(text, "python"):
        return "Python is a popular programming language used in automation, web development, and AI."
    elif has(text, "thank", "thanks", "thank you"):
        return "You're welcome! Happy to help."
    elif has(text, "hello", "hi", "hey"):
        return "Hello! Welcome. How can I help you today?"
    else:
        return "I'm not sure I understand. Try asking about Python, my name, or type 'help'."


def main():
    print("=" * 48)
    print("             CODEBOT - CHATBOT")
    print("Type 'help' for examples or 'exit' to stop.")
    print("=" * 48)

    while True:
        user_message = input("\nYou: ").strip()
        if not user_message:
            print("CodeBot: Please enter a message.")
            continue

        response = get_response(user_message)
        print("CodeBot:", response)

        if is_exit(user_message):
            break


if __name__ == "__main__":
    main()
