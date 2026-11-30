# PyBot – Smart Rule-Based Chatbot

## 1. Project Name
**PyBot – Smart Rule-Based Chatbot** (`CodeAlpha_BasicChatbot`)

## 2. CodeAlpha Task Number
**Task 4 – Basic Chatbot** (CodeAlpha Python Programming Internship)

## 3. Project Description
PyBot is a friendly, beginner-accessible rule-based terminal chatbot built in pure Python. It greets users based on the current time of day, personalizes responses using the user's name, recognizes natural phrasings with whole-word keyword matching, tells jokes, reports the current date and time, and maintains a session conversation history without any external AI services or paid APIs.

## 4. Objectives
- Build an interactive rule-based chatbot using Python functions, loops, and conditional logic (`if-elif`).
- Personalize conversations by asking for and remembering the user's name during the session.
- Recognize multiple natural phrasings for supported intents while avoiding false-positive substring matches.
- Provide time-aware greetings (`Good morning`, `Good afternoon`, `Good evening`) using `datetime`.
- Record and display session conversation history on demand.

## 5. Features
- **Time-Based Greetings:** Automatically selects morning, afternoon, or evening greeting using `datetime`.
- **Personalized Interaction:** Greets the user by name throughout the conversation.
- **Keyword & Phrase Recognition:** Understands varied phrasings such as `"What is your name?"`, `"Tell me your name"`, and `"Who are you?"` using word-boundary matching.
- **Built-In Conversational Commands:** Supports greetings (`hello`, `hi`, `hey`), small talk (`how are you?`, `what can you do?`, `thank you`), `help`, programming jokes, current time, today's date, `history`, and exit commands (`bye`, `goodbye`, `exit`, `quit`).
- **Session Conversation History:** Stores all user and bot messages with timestamps in memory and displays them via `history` / `show history`.
- **Safe Input Handling:** Handles uppercase/lowercase text, extra spaces, punctuation, empty inputs, and unknown questions gracefully without crashing.

## 6. Technologies Used
- **Language:** Python 3
- **Standard Libraries:** `datetime`, `re`, `random`, `unittest`
- **External Dependencies:** None (no external AI services, ML models, or paid APIs)

## 7. Python Version Requirements
- **Python 3.8 or higher** (tested on **Python 3.12.2**).

## 8. Folder Structure
```text
CodeAlpha_BasicChatbot/
│
├── chatbot.py               # Main terminal UI loop and session flow
├── responses.py             # Input normalization, intent classification & replies
├── conversation.py          # In-memory session conversation history manager
├── screenshots/
│   └── pybot_conversation.png
├── tests/
│   └── test_chatbot.py      # Automated unittest suite (13 tests)
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Installation Instructions
1. Clone or download the repository:
   ```bash
   git clone https://github.com/<your-username>/CodeAlpha_BasicChatbot.git
   cd CodeAlpha_BasicChatbot
   ```
2. Verify Python 3 is installed (no external packages need to be installed):
   ```bash
   python --version
   ```
   *(On Windows, if `python` points to the Microsoft Store alias, run using the full path to your installed `python.exe`.)*

## 10. Execution Commands
Run the chatbot from the `CodeAlpha_BasicChatbot` directory:
```bash
python chatbot.py
```

Run the automated test suite:
```bash
python -m unittest discover -s tests -v
```

## 11. Example Input and Output
```text
====================================
           PYBOT CHATBOT
====================================

Bot: Good afternoon! Welcome to PyBot.
Bot: What is your name?

User: Sania

Bot: Nice to meet you, Sania!

Bot: How can I help you today? (Type 'help' for commands)

User: Hello

Bot: Good afternoon, Sania! How can I help you today?

User: What time is it?

Bot: The current time is 04:47 PM.

User: Tell me a joke

Bot: Why do programmers prefer dark mode? Because light attracts bugs!

User: history

Bot: Here is our conversation history so far:
----------------------------------------------------
CONVERSATION HISTORY (Current Session)
----------------------------------------------------
[16:47:15] Bot: Good afternoon! Welcome to PyBot.
[16:47:15] Bot: What is your name?
[16:47:15] User: Sania
...
----------------------------------------------------

User: Bye

Bot: Goodbye Sania! Have a wonderful day!
```

### Screenshots
![PyBot - Rule-Based Chatbot Conversation](screenshots/pybot_conversation.png)

### How to Capture Additional Screenshots for Submission
1. Open your terminal inside `CodeAlpha_BasicChatbot/`.
2. Run `python chatbot.py` and test greetings, `What time is it?`, `Tell me a joke`, `history`, `help`, and `bye`.
3. Press `Win + Shift + S` on Windows (or use Snipping Tool) to capture clean terminal screenshots for your GitHub repository or LinkedIn video/post.

## 12. Explanation of Main Functions
- `responses.py`:
  - `get_time_based_greeting(current_time)`: Returns `"Good morning"`, `"Good afternoon"`, or `"Good evening"` from the current hour.
  - `normalize_message(message)`: Lowercases, trims extra spaces, and strips punctuation.
  - `classify_intent(message)`: Uses word-boundary phrase matching (`\b...\b`) to map messages to intents without false substring matches.
  - `generate_response(message, user_name, current_time)`: Returns `(reply_text, intent, should_exit)` using predefined responses, `datetime` formatting, and `random.choice`.
- `conversation.py`:
  - `ConversationHistory.add_message(sender, message)`: Records timestamped messages in a list.
  - `ConversationHistory.format_history()`: Formats all session messages cleanly for display.
- `chatbot.py`:
  - `ask_user_name()`: Ensures a non-empty user name at startup.
  - `run_chatbot()`: Runs the interactive chat loop until an exit command or keyboard interrupt.

## 13. Python Concepts Used
- **Functions & Modularity:** Separating chat UI (`chatbot.py`), response logic (`responses.py`), and state management (`conversation.py`).
- **Loops & Conditionals (`if-elif-else`):** Continuous chat loop and intent-based reply branching.
- **String Processing & Regular Expressions (`re`):** Normalizing casing/whitespace/punctuation and matching whole words safely.
- **Lists & Dictionaries:** Storing jokes, varied replies, and structured conversation history entries.
- **Classes & Objects:** Simple `ConversationHistory` class for encapsulating session messages.
- **Date & Time (`datetime`) & Random (`random`):** Time-based greetings, live clock/date responses, and randomized replies.
- **Unit Testing (`unittest`):** Automated verification of intents, edge cases, and history tracking.

## 14. Testing Information
The project includes 13 automated unit tests in `tests/test_chatbot.py` covering:
- Greetings (`hello`, `hi`, `hey`) and prevention of false positives (e.g., `"which"`, `"this"`).
- Case-insensitive and whitespace-padded inputs (`"   HELLO!!!  "`).
- `"How are you?"`, `"What is your name?"`, `"Tell me your name"`, `"Who are you?"`, and `"What can you do?"`.
- Morning, afternoon, and evening time-based greetings.
- `help`, `thank you`, jokes, current time, and today's date.
- Session conversation history recording and formatting.
- Unknown questions, empty inputs, and exit commands (`bye`, `goodbye`, `exit`, `quit`).

## 15. Future Improvements
- Save session conversation logs to an optional `.txt` transcript file upon exit.
- Add more conversational topics such as basic math calculations, study tips, or Python quiz mode.
- Support custom response dictionaries loaded from a local JSON file.
