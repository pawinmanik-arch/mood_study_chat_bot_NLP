# chatbot/bot.py
from chatbot.sentiment import detect_mood
from chatbot.rag import retrieve_study_info
from utils.helpers import log_interaction
from config import RAG_ENABLED

def respond(user_input):
    # Detect mood internally
    mood = detect_mood(user_input)

    # Generate answer using Gemini
    if RAG_ENABLED:
        answer = retrieve_study_info(user_input, mood=mood)
    else:
        answer = "Sorry, I cannot answer right now."

    # Log interaction including mood
    log_interaction(user_input, mood, answer)

    # Return only the answer to the user (no mood or tip shown)
    return answer
