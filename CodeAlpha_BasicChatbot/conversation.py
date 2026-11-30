"""
conversation.py
---------------
Manages the current session's conversation history in memory
(without requiring a database).
"""

from datetime import datetime


class ConversationHistory:
    """Stores and formats messages exchanged during a PyBot chat session."""

    def __init__(self):
        self.messages = []

    def add_message(self, sender, message, timestamp=None):
        """Record a single message from either the user or the bot."""
        entry_time = timestamp or datetime.now().strftime("%H:%M:%S")
        self.messages.append(
            {
                "timestamp": entry_time,
                "sender": sender,
                "message": message,
            }
        )

    def get_history(self):
        """Return a copy of all recorded conversation entries."""
        return list(self.messages)

    def is_empty(self):
        """Return True if no messages have been recorded yet."""
        return len(self.messages) == 0

    def clear_history(self):
        """Clear all messages stored in the current session."""
        self.messages.clear()

    def format_history(self):
        """Format the session conversation history for terminal display."""
        if self.is_empty():
            return "No conversation history recorded yet in this session."

        lines = [
            "-" * 52,
            "CONVERSATION HISTORY (Current Session)",
            "-" * 52,
        ]
        for entry in self.messages:
            lines.append(f"[{entry['timestamp']}] {entry['sender']}: {entry['message']}")
        lines.append("-" * 52)
        return "\n".join(lines)
