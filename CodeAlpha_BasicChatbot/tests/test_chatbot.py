"""
test_chatbot.py
---------------
Automated unit tests for PyBot (CodeAlpha Task 4) using Python's unittest module.
"""

import os
import sys
import unittest
from datetime import datetime

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from conversation import ConversationHistory
from responses import (
    JOKES,
    classify_intent,
    generate_response,
    get_time_based_greeting,
)


class TestPyBotChatbot(unittest.TestCase):
    """Test suite covering all PyBot conversation, keyword, time, and history features."""

    def setUp(self):
        self.fixed_time = datetime(2026, 11, 30, 14, 30, 0)  # 2:30 PM (afternoon)

    def test_01_hello(self):
        reply, intent, should_exit = generate_response("hello", user_name="Sania", current_time=self.fixed_time)
        self.assertEqual(intent, "greeting")
        self.assertFalse(should_exit)
        self.assertIn("Sania", reply)

    def test_02_hi_and_no_false_positive(self):
        reply, intent, should_exit = generate_response("hi", user_name="Sania", current_time=self.fixed_time)
        self.assertEqual(intent, "greeting")
        self.assertFalse(should_exit)
        self.assertIn("Sania", reply)

        # Ensure substring 'hi' inside 'which' or 'this' does NOT trigger greeting
        self.assertEqual(classify_intent("which book is this?"), "unknown")

    def test_03_uppercase_and_whitespace_messages(self):
        reply, intent, _ = generate_response("   HELLO!!!  ", user_name="Sania", current_time=self.fixed_time)
        self.assertEqual(intent, "greeting")
        self.assertIn("Sania", reply)

        reply2, intent2, _ = generate_response("   HOW ARE YOU?  ", user_name="Sania")
        self.assertEqual(intent2, "how_are_you")
        self.assertIn("great", reply2.lower())

    def test_04_how_are_you(self):
        reply, intent, should_exit = generate_response("How are you?", user_name="Sania")
        self.assertEqual(intent, "how_are_you")
        self.assertFalse(should_exit)
        self.assertIn("Sania", reply)

    def test_05_introduction_phrasings(self):
        for phrase in ["What is your name?", "Tell me your name", "Who are you?"]:
            reply, intent, should_exit = generate_response(phrase, user_name="Sania")
            self.assertEqual(intent, "identity")
            self.assertFalse(should_exit)
            self.assertIn("PyBot", reply)

        cap_reply, cap_intent, _ = generate_response("What can you do?", user_name="Sania")
        self.assertEqual(cap_intent, "capabilities")
        self.assertIn("help", cap_reply.lower())

    def test_06_keyword_recognition_and_time_greetings(self):
        self.assertEqual(get_time_based_greeting(datetime(2026, 11, 30, 9, 0)), "Good morning")
        self.assertEqual(get_time_based_greeting(datetime(2026, 11, 30, 14, 0)), "Good afternoon")
        self.assertEqual(get_time_based_greeting(datetime(2026, 11, 30, 20, 0)), "Good evening")

        thanks_reply, thanks_intent, _ = generate_response("Thank you so much!", user_name="Sania")
        self.assertEqual(thanks_intent, "thanks")
        self.assertIn("Sania", thanks_reply)

    def test_07_help(self):
        reply, intent, should_exit = generate_response("help", user_name="Sania")
        self.assertEqual(intent, "help")
        self.assertFalse(should_exit)
        self.assertIn("what time is it", reply.lower())
        self.assertIn("bye", reply.lower())

    def test_08_jokes(self):
        reply, intent, should_exit = generate_response("Tell me a joke", user_name="Sania")
        self.assertEqual(intent, "joke")
        self.assertFalse(should_exit)
        self.assertIn(reply, JOKES)

    def test_09_date_and_time(self):
        time_reply, time_intent, _ = generate_response(
            "What time is it?", user_name="Sania", current_time=self.fixed_time
        )
        self.assertEqual(time_intent, "time")
        self.assertIn("02:30 PM", time_reply)

        date_reply, date_intent, _ = generate_response(
            "What is today's date?", user_name="Sania", current_time=self.fixed_time
        )
        self.assertEqual(date_intent, "date")
        self.assertIn("November 30, 2026", date_reply)

    def test_10_conversation_history(self):
        history = ConversationHistory()
        self.assertTrue(history.is_empty())
        self.assertIn("no conversation history", history.format_history().lower())

        history.add_message("User", "Hello", timestamp="14:30:00")
        history.add_message("Bot", "Hi Sania!", timestamp="14:30:01")
        self.assertFalse(history.is_empty())
        self.assertEqual(len(history.get_history()), 2)

        formatted = history.format_history()
        self.assertIn("User: Hello", formatted)
        self.assertIn("Bot: Hi Sania!", formatted)

        _, hist_intent, _ = generate_response("show history", user_name="Sania")
        self.assertEqual(hist_intent, "history")

    def test_11_unknown_messages(self):
        reply, intent, should_exit = generate_response(
            "What is the stock price of Mars?", user_name="Sania"
        )
        self.assertEqual(intent, "unknown")
        self.assertFalse(should_exit)
        self.assertIn("help", reply.lower())

    def test_12_empty_messages(self):
        for empty_msg in ["", "   ", "\t\n"]:
            reply, intent, should_exit = generate_response(empty_msg, user_name="Sania")
            self.assertEqual(intent, "empty")
            self.assertFalse(should_exit)
            self.assertIn("type", reply.lower())

    def test_13_goodbye_and_exit(self):
        for exit_word in ["bye", "Goodbye!", "EXIT", "quit"]:
            reply, intent, should_exit = generate_response(exit_word, user_name="Sania")
            self.assertEqual(intent, "exit")
            self.assertTrue(should_exit)
            self.assertIn("Goodbye Sania", reply)


if __name__ == "__main__":
    unittest.main(verbosity=2)
