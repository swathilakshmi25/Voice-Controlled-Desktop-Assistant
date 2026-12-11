import speech_recognition as sr
import pyttsx3
import webbrowser
import os
from datetime import datetime
from urllib.parse import quote_plus

# ─────────────────────────────────────────────
#  Initialize Text-to-Speech Engine
# ─────────────────────────────────────────────
engine = pyttsx3.init()

# Optional: Set voice properties
voices = engine.getProperty('voices')
engine.setProperty('rate', 165)       # Speed of speech
engine.setProperty('volume', 1.0)     # Volume (0.0 to 1.0)

# Use a female voice if available
for voice in voices:
    if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break


def speak(text):
    """Convert text to speech and print it."""
    print(f"\n🤖 Assistant: {text}")
    engine.say(text)
    engine.runAndWait()


# ─────────────────────────────────────────────
#  Voice Input / Listening
# ─────────────────────────────────────────────
def listen():
    """Capture microphone input and convert to text using Google Speech Recognition."""
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("\n🎤 Listening... (Speak now)")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=7, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("⏱️  No speech detected. Try again.")
            return ""

    try:
        command = recognizer.recognize_google(audio)
        print(f"🗣️  You said: {command}")
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand what you said. Please try again.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is currently unavailable. Please check your internet connection.")
        return ""


# ─────────────────────────────────────────────
#  Command Execution / Processing
# ─────────────────────────────────────────────
def execute_command(command):
    """
    Match voice command to an action and execute it.
    Returns False to stop the assistant, True to continue.
    """

    # ── App Commands ──────────────────────────
    if "open notepad" in command:
        os.system("notepad.exe")
        speak("Opening Notepad for you.")

    elif "open calculator" in command:
        os.system("calc.exe")
        speak("Opening Calculator.")

    elif "open paint" in command:
        os.system("mspaint.exe")
        speak("Opening Paint.")

    elif "open file explorer" in command or "open explorer" in command:
        os.system("explorer.exe")
        speak("Opening File Explorer.")

    elif "open task manager" in command:
        os.system("taskmgr.exe")
        speak("Opening Task Manager.")

    elif "open command prompt" in command or "open cmd" in command:
        os.system("start cmd")
        speak("Opening Command Prompt.")

    # ── Browser / Website Commands ────────────
    elif "open browser" in command or "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google in your browser.")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")

    elif "open github" in command:
        webbrowser.open("https://www.github.com")
        speak("Opening GitHub.")

    elif "open gmail" in command:
        webbrowser.open("https://mail.google.com")
        speak("Opening Gmail.")

    elif "open maps" in command or "open google maps" in command:
        webbrowser.open("https://maps.google.com")
        speak("Opening Google Maps.")

    elif "open wikipedia" in command:
        webbrowser.open("https://www.wikipedia.org")
        speak("Opening Wikipedia.")

    # ── Search Commands ───────────────────────
    elif command.startswith("search for ") or command.startswith("search "):
        query = command.replace("search for ", "").replace("search ", "", 1)
        webbrowser.open("https://www.google.com/search?q=" + quote_plus(query))
        speak(f"Searching Google for {query}.")

    elif command.startswith("youtube search ") or command.startswith("search youtube for "):
        query = command.replace("youtube search ", "").replace("search youtube for ", "")
        webbrowser.open("https://www.youtube.com/results?search_query=" + quote_plus(query))
        speak(f"Searching YouTube for {query}.")

    elif command.startswith("wikipedia search ") or command.startswith("search wikipedia for "):
        query = command.replace("wikipedia search ", "").replace("search wikipedia for ", "")
        webbrowser.open("https://en.wikipedia.org/wiki/Special:Search?search=" + quote_plus(query))
        speak(f"Searching Wikipedia for {query}.")

    # ── Date and Time ─────────────────────────
    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}.")

    elif "date" in command:
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        speak(f"Today is {current_date}.")

    elif "day" in command:
        today = datetime.now().strftime("%A")
        speak(f"Today is {today}.")

    # ── System Commands ───────────────────────
    elif "volume up" in command:
        # Windows: increase volume via nircmd or key simulation
        os.system("nircmd.exe changesysvolume 5000")
        speak("Increasing volume.")

    elif "volume down" in command:
        os.system("nircmd.exe changesysvolume -5000")
        speak("Decreasing volume.")

    elif "mute" in command:
        os.system("nircmd.exe mutesysvolume 1")
        speak("Muting the system volume.")

    elif "unmute" in command:
        os.system("nircmd.exe mutesysvolume 0")
        speak("Unmuting the system volume.")

    elif "sleep" in command or "hibernate" in command:
        speak("Putting the computer to sleep. Goodbye!")
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return False

    elif "shutdown" in command or "shut down" in command:
        speak("Shutting down the computer. Goodbye!")
        os.system("shutdown /s /t 5")
        return False

    elif "restart" in command:
        speak("Restarting the computer. See you soon!")
        os.system("shutdown /r /t 5")
        return False

    # ── Assistant Meta Commands ───────────────
    elif "hello" in command or "hi" in command or "hey" in command:
        speak("Hello! How can I help you today?")

    elif "how are you" in command:
        speak("I am doing great, thank you for asking! Ready to assist you.")

    elif "what is your name" in command or "who are you" in command:
        speak("I am your Voice Controlled Desktop Assistant, here to make your life easier!")

    elif "what can you do" in command or "help" in command:
        speak(
            "I can open applications like Notepad, Calculator, Paint, and File Explorer. "
            "I can open websites like Google, YouTube, Gmail, and Wikipedia. "
            "I can search Google, YouTube, and Wikipedia. "
            "I can tell you the current time and date. "
            "Say Exit or Stop to quit."
        )

    elif "thank you" in command or "thanks" in command:
        speak("You are welcome! Happy to help.")

    # ── Exit Commands ─────────────────────────
    elif "exit" in command or "stop" in command or "quit" in command or "bye" in command:
        speak("Goodbye! Have a wonderful day. See you next time!")
        return False

    # ── Unrecognized Command ──────────────────
    else:
        speak(f"Sorry, I did not understand the command: '{command}'. Please try again or say 'help'.")

    return True


# ─────────────────────────────────────────────
#  Main Entry Point
# ─────────────────────────────────────────────
def main():
    print("=" * 55)
    print("   🎙️  Voice Controlled Desktop Assistant")
    print("=" * 55)
    print("  Say 'help' to hear available commands.")
    print("  Say 'exit' or 'stop' to quit.")
    print("=" * 55)

    speak("Welcome! I am your Voice Controlled Desktop Assistant. How can I help you today?")

    running = True
    while running:
        command = listen()
        if command:
            running = execute_command(command)

    print("\n✅ Assistant stopped. Goodbye!")


if __name__ == "__main__":
    main()
