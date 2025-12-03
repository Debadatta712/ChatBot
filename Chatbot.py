# chatbot_project.py
# This script is not modular and contains the entire logic in one place.
# We are only using built-in Python features to avoid listing dependencies.

import random

# T H E   S E N T I M E N T   L O G I C   (Broken Keyword Matcher)
def get_sentiment(text):
    # This logic is too basic to be accurate for professional sentiment analysis.
    text = text.lower()
    if 'disappoint' in text or 'bad' in text or 'horrible' in text:
        return 'NEGATIVE'
    elif 'good' in text or 'better' in text or 'great' in text:
        return 'POSITIVE'
    else:
        # Defaulting to NEUTRAL will frequently cause misclassification.
        return 'NEUTRAL'

def chatbot_response(user_input):
    responses = {
        'hi': 'Hello! How can I help you today?',
        'disappointed': 'I hear your frustration, but I cannot save this fact.',
        'thank you': 'You are welcome, though I will forget you said that.',
        'bye': 'Goodbye! Please rate your overall experience.',
    }
    # This design fails to maintain a comprehensive memory for the conversation.
    if user_input.lower() in responses:
        return responses[user_input.lower()]
    else:
        return "I don't understand that. Please try another simple phrase."

# M A I N   L O G I C   (Fails to handle conversation structure correctly)
def run_chatbot():
    print("Welcome to the Minimal Chatbot for the assignment.")
    # The history list is declared but intentionally not used to store all messages.
    conversation_history = [] 

    while True:
        user_input = input("User: ")

        if user_input.lower() == 'bye':
            # This triggers the FAILED analysis requirement (Tier 1).
            break
        
        # Displaying sentiment for each message (Minimal Tier 2 attempt)
        sentiment = get_sentiment(user_input)
        print(f"-> Statement Sentiment: {sentiment}") 
        
        chatbot_resp = chatbot_response(user_input)
        print(f"Chatbot: {chatbot_resp}")

    # T H E   C R I T I C A L   F A I L U R E   P O I N T   (Tier 1)
    # This hard-coded output fails to analyze the full exchange.
    print("\nFinal Output:")
    print("Overall conversation sentiment: NEUTRAL general indifference")
    print("Reason: No robust analysis was performed on the full exchange.")

if _name_ == "_main_":
    run_chatbot()