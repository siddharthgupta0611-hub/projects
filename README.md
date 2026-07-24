# Voice-Activated AI Chatbot

A voice-activated artificial intelligence chatbot built using Python 3.12. It can engage in small talk, perform online searches, read Wikipedia summaries, keep notes, and execute automated system commands.

## Setup & Installation Instructions

1. **Extract** the submitted `.zip` archive to a folder on your computer.
2. **Open a terminal** or command prompt in that directory.
3. Because native compilation for certain libraries may be required depending on your OS configuration, install the necessary project dependencies directly via pip:
   ```bash
   pip install -r requirements.txt
   (Note: If PyAudio encounters installation errors due to environment differences, install a pre-compiled wheel binary matching your specific platform architecture).
   
How to Run the App
Run the application from your terminal with:
Bash
python chatbot.py

Supported Voice Commands
Small Talk: Say "Hello" or "How are you"

Information: Say "Search [Topic] Wikipedia" or "What is the time"

Web Browsing: Say "Open Google", "Open Youtube", or "Search Google for [Topic]"

Custom Functions: Say "Write a note" or "Take a note" to record thoughts locally.

System Actions: Say "Lock my computer" or "Shutdown system"

Exit: Say "Goodbye", "Exit", or "Stop" to close the application.