import re
import difflib
from datetime import datetime

INTENTS = {
    "hi": "Hello! How can I assist you today?",
    "hello": "Hi there! Feel free to ask me anything.",
    "hey": "Hey! What can I help you with?",
    "what is your name": "I am a Python NLP Chatbot prototype.",
    "who created you": "I was built by Balamurugan using Python and Natural Language Processing concepts.",
    "what technologies do you use": "I use Python, regular expressions for text preprocessing, and sequence similarity matching.",
    "what is nlp": "NLP stands for Natural Language Processing—it helps computers understand and respond to human language.",
    "what is the time": "LIVE_TIME",
    "help": "You can ask about my name, technologies used, NLP basics, or current time. Type 'exit' to quit.",
    "thank you": "You're welcome! Let me know if you need anything else.",
    "bye": "Goodbye! Have a great day."
}

def preprocess_text(text):
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text

def format_reply(intent_key):
    if intent_key == "what is the time":
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."
    return INTENTS[intent_key]

def get_response(user_query):
    cleaned_query = preprocess_text(user_query)

    if not cleaned_query:
        return "Please enter a valid message."

    if cleaned_query in INTENTS:
        return format_reply(cleaned_query)

    matches = difflib.get_close_matches(cleaned_query, INTENTS.keys(), n=1, cutoff=0.55)
    if matches:
        return format_reply(matches[0])

    return "Sorry, I did not understand that. Type 'help' to see what I can answer."

def start_chat():
    print("=== Python NLP Chatbot ===")
    print("Type 'help' for options or 'exit' to end the conversation.\n")

    while True:
        user_input = input("You: ")
        if preprocess_text(user_input) in ["exit", "quit"]:
            print("Bot: Chat session ended. Goodbye!")
            break

        reply = get_response(user_input)
        print("Bot:", reply)

if __name__ == "__main__":
    start_chat()