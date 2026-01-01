# chatbot/rag.py
from openai import OpenAI
from config import GEMINI_API_KEY

client = OpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

def retrieve_study_info(user_input, mood=None):
    """
    Generate a concise study answer using Gemini AI.
    """
    prompt = f"""
You are a helpful study assistant.
Answer the user's question clearly and concisely.
Do NOT include greetings, pleasantries, or unnecessary text.
Respond directly to the question.
Encourage the user if the user is found in a bad mood 
The answer must be complete,it should be a complete sentence and must be meaningful

User mood: {mood if mood else 'neutral'}
User asks: {user_input}
"""

    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content.strip()
