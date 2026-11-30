"""
chatbot.py
----------
Main terminal interface for PyBot, a friendly rule-based chatbot
(CodeAlpha Python Programming Internship - Task 4).
"""

from conversation import ConversationHistory
from responses import generate_response, get_time_based_greeting


def print_banner():
    """Print the PyBot terminal header."""
    print("=" * 36)
    print("           PYBOT CHATBOT")
    print("=" * 36)


def ask_user_name():
    """Prompt the user for their name and ensure it is non-empty."""
    while True:
        name = input("\nUser: ").strip()
        if name:
            return name
        print("Bot: Please enter your name so I know what to call you!")


def run_chatbot():
    """Run the interactive PyBot chat session."""
    history = ConversationHistory()
    print_banner()

    greeting = get_time_based_greeting()
    welcome_msg = f"{greeting}! Welcome to PyBot."
    ask_name_msg = "What is your name?"

    print(f"\nBot: {welcome_msg}")
    print(f"Bot: {ask_name_msg}")
    history.add_message("Bot", welcome_msg)
    history.add_message("Bot", ask_name_msg)

    try:
        user_name = ask_user_name()
    except (EOFError, KeyboardInterrupt):
        print("\nBot: Goodbye! Have a wonderful day!")
        return

    history.add_message("User", user_name)

    intro_msg = f"Nice to meet you, {user_name}!"
    prompt_msg = "How can I help you today? (Type 'help' for commands)"
    print(f"\nBot: {intro_msg}")
    print(f"\nBot: {prompt_msg}")
    history.add_message("Bot", intro_msg)
    history.add_message("Bot", prompt_msg)

    while True:
        try:
            user_input = input("\nUser: ")
        except (EOFError, KeyboardInterrupt):
            farewell = f"Goodbye {user_name}! Have a wonderful day!"
            print(f"\nBot: {farewell}")
            break

        reply, intent, should_exit = generate_response(user_input, user_name=user_name)

        if intent == "empty":
            print(f"\nBot: {reply}")
            continue

        history.add_message("User", user_input.strip())

        if intent == "history":
            print(f"\nBot: {reply}")
            print(history.format_history())
            history.add_message("Bot", "[Displayed conversation history]")
        else:
            print(f"\nBot: {reply}")
            history.add_message("Bot", reply)

        if should_exit:
            break


if __name__ == "__main__":
    run_chatbot()
