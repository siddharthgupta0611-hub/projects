import speech_recognition as sr
import pyttsx3
import wikipediaapi
import webbrowser
import datetime
import os
import time
import subprocess
import ctypes

# Initialize Text-to-Speech Engine
engine = pyttsx3.init('sapi5') # 'sapi5' is for Windows. Use 'nsss' for Mac or 'espeak' for Linux.
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id) # 0 for male voice, 1 for female voice

def speak(audio):
    """Makes the chatbot speak out loud."""
    print(f"Chatbot: {audio}")
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    """Greets the user based on the current time of day."""
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    
    speak("I am your AI assistant. How can I help you today?")

def takeCommand():
    """Listens to the user's microphone and converts it to text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1.0 # Adjusts for pauses in speech
        r.adjust_for_ambient_noise(source, duration=1) # Helps with background noise
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        # Error handling for unrecognized speech
        print("Say that again please...")
        return "None"
    
    return query.lower()

# Main Execution Loop
if __name__ == "__main__":
    wishMe()
    
    # Initialize Wikipedia API with a required user-agent string
    wiki = wikipediaapi.Wikipedia(
        user_agent='MyVoiceChatbot/1.0 (contact@example.com)',
        language='en'
    )

    while True:
        query = takeCommand()

        # 1. Basic Interaction / Small Talk
        if 'hello' in query or 'hi' in query:
            speak("Hello there! Hope you are having a great day.")

        elif 'how are you' in query:
            speak("I am doing great, thank you for asking! How are you?")

        # 2. Wikipedia Search
        elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "").strip()
            page = wiki.page(query)
            
            if page.exists():
                # Fetch summary and split to get the first 2 sentences[cite: 1]
                summary = ".".join(page.summary.split(".")[:2]) + "."
                speak("According to Wikipedia...")
                speak(summary)
            else:
                speak("Sorry, I couldn't find any matching page on Wikipedia.")

        # 3. Web Browsing[cite: 1]
        elif 'open google' in query:
            speak("Opening Google")
            webbrowser.open("google.com")

        elif 'open youtube' in query:
            speak("Opening Youtube")
            webbrowser.open("youtube.com")

        elif 'search google for' in query:
            search_query = query.replace("search google for", "").strip()
            speak(f"Searching Google for {search_query}")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")

        # 4. System Information[cite: 1]
        elif 'the time' in query or 'what time is it' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        # 5. System Automation / Commands[cite: 1]
        elif 'lock my computer' in query:
            speak("Locking the device")
            ctypes.windll.user32.LockWorkStation()

        elif 'shutdown system' in query:
            speak("Hold on a second! Your system is shutting down.")
            # For Windows. Use 'sudo shutdown -h now' for Mac/Linux
            os.system("shutdown /s /t 1") 

        # 6. Custom Command: Writing a Note[cite: 1]
        elif 'write a note' in query or 'take a note' in query:
            speak("What should I write, sir?")
            note_content = takeCommand()
            if note_content != "none":
                with open("notes.txt", "a") as f:
                    f.write(f"{datetime.datetime.now()}: {note_content}\n")
                speak("I've successfully saved the note.")
            else:
                speak("I didn't catch that. Note cancelled.")

        # 7. Exit Strategy
        elif 'goodbye' in query or 'exit' in query or 'stop' in query:
            speak("Goodbye! Have a wonderful day.")
            break