# main.py
from chatbot.bot import respond

def main():
    print("💡 Welcome to Mood-Based Study Assistant! 💡")
    print("Type 'exit' or 'quit' anytime to leave.")
    print("\nYou can ask things like:")
    print(" - I am stressed about exams")
    print(" - I feel happy today")
    print(" - How do loops work?")
    print(" - Python dictionaries?\n")
    
    print("✨ The assistant detects your mood, gives study tips, and generates answers dynamically using Gemini AI!\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            print("⚠️ Please type something or 'exit' to quit.\n")
            continue
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye! Keep learning and stay motivated!")
            break

        try:
            # Get response from bot (Gemini generates the answer)
            response = respond(user_input)

            # Print response with clear formatting
            print("\n📌 Bot Response:")
            print("-" * 50)
            print(response)
            print("-" * 50 + "\n")

        except Exception as e:
            print("⚠️ Something went wrong while generating the response.")
            print(f"Error: {str(e)}\n")
            print("Try again or type 'exit' to quit.\n")

if __name__ == "__main__":
    main()
