"""
responses.py
------------
Handles message normalization, keyword-based intent recognition,
time-based greetings, and predefined responses for PyBot.
"""

import random
import re
from datetime import datetime

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the Python programmer wear glasses? Because they couldn't C#!",
    "What do you call 8 hobbits? A hobbyte!",
    "Why was the computer cold? Because it left its Windows open!",
]

THANKS_RESPONSES = [
    "You're welcome, {name}! Happy to help.",
    "Anytime, {name}! Let me know if you need anything else.",
    "Glad I could help, {name}!",
]

UNKNOWN_RESPONSES = [
    "I'm not sure I understand that yet, {name}. Type 'help' to see what I can do!",
    "Hmm, I don't have an answer for that, {name}. Try typing 'help' for supported commands.",
    "Sorry {name}, I didn't quite get that. You can ask me the time, date, a joke, or type 'help'.",
]

HELP_TEXT = (
    "Here are the commands and topics you can try:\n"
    "  - Greetings        : hello, hi, hey\n"
    "  - Introduction     : what is your name?, who are you?, tell me your name\n"
    "  - Small talk       : how are you?, what can you do?, thank you\n"
    "  - Date & Time      : what time is it?, what is today's date?\n"
    "  - Fun              : tell me a joke\n"
    "  - Session History  : history, show history\n"
    "  - Exit             : bye, goodbye, exit, quit"
)


def get_time_based_greeting(current_time=None):
    """Return Good morning, Good afternoon, or Good evening based on local time."""
    now = current_time or datetime.now()
    hour = now.hour
    if hour < 12:
        return "Good morning"
    if hour < 17:
        return "Good afternoon"
    return "Good evening"


def normalize_message(message):
    """
    Lowercase, trim extra spaces, and remove common punctuation
    so phrasings like '  HELLO!! ' match cleanly.
    """
    if not isinstance(message, str):
        return ""
    cleaned = message.strip().lower()
    cleaned = re.sub(r"[^\w\s']", " ", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def _contains_any_phrase(text, phrases):
    """Match whole words or phrases using regex word boundaries to avoid false positives."""
    for phrase in phrases:
        pattern = r"\b" + re.escape(phrase) + r"\b"
        if re.search(pattern, text):
            return True
    return False


def classify_intent(message):
    """
    Classify a user message into a supported chatbot intent using
    keyword and phrase matching.
    """
    cleaned = normalize_message(message)
    if not cleaned:
        return "empty"

    # Check exit commands first
    if _contains_any_phrase(cleaned, ["bye", "goodbye", "exit", "quit", "see you"]):
        return "exit"

    if _contains_any_phrase(
        cleaned, ["history", "show history", "conversation history", "view history"]
    ):
        return "history"

    if _contains_any_phrase(cleaned, ["help", "commands", "command list"]):
        return "help"

    if _contains_any_phrase(
        cleaned,
        ["what time is it", "current time", "tell me the time", "what is the time", "time"],
    ):
        return "time"

    if _contains_any_phrase(
        cleaned,
        [
            "what is today's date",
            "what is todays date",
            "today's date",
            "todays date",
            "what is the date",
            "current date",
            "date",
        ],
    ):
        return "date"

    if _contains_any_phrase(cleaned, ["tell me a joke", "joke", "make me laugh"]):
        return "joke"

    if _contains_any_phrase(
        cleaned, ["what can you do", "what do you do", "your capabilities", "your features"]
    ):
        return "capabilities"

    if _contains_any_phrase(
        cleaned,
        [
            "what is your name",
            "what's your name",
            "whats your name",
            "tell me your name",
            "who are you",
            "introduce yourself",
        ],
    ):
        return "identity"

    if _contains_any_phrase(
        cleaned, ["how are you", "how are u", "how r u", "how are you doing"]
    ):
        return "how_are_you"

    if _contains_any_phrase(cleaned, ["thank you", "thanks", "thx", "thank u"]):
        return "thanks"

    if _contains_any_phrase(
        cleaned, ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
    ):
        return "greeting"

    return "unknown"


def generate_response(message, user_name="Friend", current_time=None):
    """
    Generate a response for the given user message.

    Returns:
        tuple: (reply_text: str, intent: str, should_exit: bool)
    """
    now = current_time or datetime.now()
    intent = classify_intent(message)
    name = user_name.strip() if isinstance(user_name, str) and user_name.strip() else "Friend"

    if intent == "empty":
        return "Please type a message so I can reply! Type 'help' to see commands.", intent, False

    if intent == "exit":
        return f"Goodbye {name}! Have a wonderful day!", intent, True

    if intent == "greeting":
        time_greeting = get_time_based_greeting(now)
        greetings = [
            f"{time_greeting}, {name}! How can I help you today?",
            f"Hi {name}! Great to chat with you. How can I help?",
            f"Hello {name}! What would you like to talk about?",
        ]
        return random.choice(greetings), intent, False

    if intent == "how_are_you":
        return (
            f"I'm doing great, {name}, thanks for asking! How are you doing today?",
            intent,
            False,
        )

    if intent == "identity":
        return (
            "I'm PyBot, a friendly rule-based Python chatbot built for the CodeAlpha internship!",
            intent,
            False,
        )

    if intent == "capabilities":
        return (
            "I can greet you based on the time of day, chat with simple phrases, "
            "tell you the current time and date, share programming jokes, and show "
            "your session conversation history. Type 'help' anytime!",
            intent,
            False,
        )

    if intent == "thanks":
        return random.choice(THANKS_RESPONSES).format(name=name), intent, False

    if intent == "help":
        return HELP_TEXT, intent, False

    if intent == "joke":
        return random.choice(JOKES), intent, False

    if intent == "time":
        formatted_time = now.strftime("%I:%M %p")
        return f"The current time is {formatted_time}.", intent, False

    if intent == "date":
        formatted_date = now.strftime("%A, %B %d, %Y")
        return f"Today's date is {formatted_date}.", intent, False

    if intent == "history":
        return "Here is our conversation history so far:", intent, False

    return random.choice(UNKNOWN_RESPONSES).format(name=name), intent, False
