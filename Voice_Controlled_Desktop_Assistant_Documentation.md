# Voice Controlled Desktop Assistant Using Speech Recognition

## 1. Project Title

**Voice Controlled Desktop Assistant Using Speech Recognition**

## 2. Abstract

The Voice Controlled Desktop Assistant is a Python-based application that allows users to control their desktop computers using voice commands. The system uses speech recognition technology to convert spoken words into text and Natural Language Processing (NLP) techniques to understand user commands.

The assistant can perform tasks such as opening applications, searching the internet, telling the current time, opening websites, and executing basic system operations. It uses Python libraries such as SpeechRecognition, pyttsx3, and PyAudio.

The main objective is to provide a hands-free computing experience, improve productivity, and make computer interaction easier and more accessible.

## 3. Objectives

1. Develop a desktop assistant controlled by voice commands.
2. Convert speech into text using speech recognition.
3. Understand user commands and process them.
4. Perform desktop operations automatically.
5. Provide voice responses using text-to-speech technology.
6. Reduce manual interaction with the computer.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| SpeechRecognition | Converts voice into text |
| PyAudio | Captures microphone input |
| pyttsx3 | Converts text into speech |
| NLP | Understands user commands |
| OS module | Performs system operations |
| webbrowser | Opens websites |

## 5. Hardware and Software Requirements

### Hardware Requirements
- Laptop or desktop computer
- Microphone
- Speakers or headphones
- Minimum 4 GB RAM

### Software Requirements
- Windows 10/11
- Python 3.10 or later
- VS Code or Python IDLE
- Internet connection for Google speech recognition

## 6. System Architecture

The system follows this workflow:

```text
+----------------------+
|   User Voice Input   |
|     (Microphone)     |
+----------------------+
           |
           v
+----------------------+
| Speech Recognition   |
|  Speech to Text      |
+----------------------+
           |
           v
+----------------------+
| Command Processing   |
|        (NLP)         |
+----------------------+
           |
           v
+----------------------+
|    Task Execution    |
| Open apps / websites |
+----------------------+
           |
           v
+----------------------+
|    Voice Response    |
|    Text to Speech    |
+----------------------+
```

## 7. Modules

| Module | Description |
|---|---|
| Voice Input | Captures the user's voice through a microphone |
| Speech Recognition | Converts spoken commands into text |
| Command Processing | Identifies the command using keyword-based NLP |
| Task Execution | Performs the requested desktop operation |
| Text-to-Speech | Provides voice feedback to the user |

## 8. Implementation Procedure

1. Install Python on the computer.
2. Install Visual Studio Code or use Python IDLE.
3. Create a project folder named `Voice_Assistant`.
4. Create a Python file named `assistant.py`.
5. Install the required Python libraries.
6. Write the voice assistant program.
7. Connect a microphone to the computer.
8. Run the Python program.
9. Speak commands into the microphone.
10. The assistant recognizes and executes the commands.

## 9. Installation of Required Libraries

Check that Python is installed:

```bash
python --version
```

Install the required libraries using Command Prompt or the VS Code terminal:

```bash
python -m pip install SpeechRecognition
python -m pip install pyttsx3
python -m pip install PyAudio
```

**Note:** If PyAudio installation fails on Windows, try a compatible Python version and an available PyAudio wheel. Make sure the Python version and wheel architecture match.

## 10. Python Program

Save the following code as `assistant.py`.

```python
import speech_recognition as sr
import pyttsx3
import webbrowser
import os
from datetime import datetime
from urllib.parse import quote_plus

# Initialize speech engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Capture voice input
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I could not understand.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""

# Process voice commands
def execute_command(command):

    if "open notepad" in command:
        os.system("notepad.exe")
        speak("Opening Notepad")

    elif "open calculator" in command:
        os.system("calc.exe")
        speak("Opening Calculator")

    elif "open browser" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening browser")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        speak("The current time is " + current_time)

    elif command.startswith("search for "):
        query = command.replace("search for ", "", 1)
        webbrowser.open(
            "https://www.google.com/search?q=" + quote_plus(query)
        )
        speak("Searching for " + query)

    elif "exit" in command or "stop assistant" in command:
        speak("Goodbye. Have a nice day.")
        return False

    else:
        speak("Sorry, command not recognized.")

    return True

# Main program
def main():
    speak("Welcome! Voice assistant started.")

    running = True

    while running:
        command = listen()

        if command:
            running = execute_command(command)

if __name__ == "__main__":
    main()
```

## 11. How to Run the Project

1. Open VS Code.
2. Open the `Voice_Assistant` folder.
3. Create or open `assistant.py`.
4. Paste the Python program and save it.
5. Open the terminal in VS Code.
6. Run:

```bash
python assistant.py
```

7. Allow microphone access if Windows asks.
8. Speak clearly into the microphone.

## 12. Sample Input and Output

| Voice Command | Expected Output |
|---|---|
| Open Notepad | Opens Notepad |
| Open Calculator | Opens Calculator |
| Open YouTube | Opens YouTube |
| Open Browser | Opens Google |
| What is the time? | Speaks the current time |
| Search for Python tutorials | Searches Google |
| Exit | Stops the assistant |

### Sample Execution

```text
Assistant: Welcome! Voice assistant started.

Listening...
You said: Open Notepad
Assistant: Opening Notepad

Listening...
You said: What is the time?
Assistant: The current time is 07:30 PM

Listening...
You said: Open YouTube
Assistant: Opening YouTube

Listening...
You said: Exit
Assistant: Goodbye. Have a nice day.
```

*The time shown above is only an example.*

## 13. Testing

| Test Case | Input | Expected Result |
|---|---|---|
| TC01 | Open Notepad | Notepad opens |
| TC02 | Open Calculator | Calculator opens |
| TC03 | Open YouTube | YouTube opens |
| TC04 | What is the time? | Current time is announced |
| TC05 | Search for Java | Google search opens |
| TC06 | Exit | Assistant stops |
| TC07 | Unrecognized command | Error response is spoken |

## 14. Advantages

- Hands-free computer operation.
- Easy to use and understand.
- Saves time and effort.
- Improves productivity.
- Provides voice-based interaction.
- Useful for users who have difficulty using a keyboard or mouse.

## 15. Limitations

- Requires a microphone.
- Google speech recognition requires an internet connection.
- Background noise can affect recognition accuracy.
- Recognizes only the commands implemented in the program.
- Some applications may not open if unavailable on the computer.

## 16. Future Enhancements

1. Add AI-based natural language understanding.
2. Add multilingual voice recognition.
3. Integrate an AI conversational assistant.
4. Add email sending through voice commands.
5. Add voice-controlled file management.
6. Develop a graphical user interface (GUI).
7. Add offline speech recognition.

## 17. Applications

- Personal desktop assistance.
- Educational environments.
- Office automation.
- Hands-free computer usage.
- Accessibility support.
- Productivity enhancement.

## 18. Conclusion

The Voice Controlled Desktop Assistant using Speech Recognition is a useful Python-based application that enables users to interact with their computers through voice commands. It combines speech recognition, command processing, and text-to-speech technologies to perform basic desktop operations.

The project demonstrates how speech processing and automation can improve human-computer interaction. In the future, advanced NLP and AI technologies can be integrated to make the assistant more intelligent and efficient.

## 19. References

1. Python Official Documentation: https://docs.python.org/3/
2. SpeechRecognition Library: https://pypi.org/project/SpeechRecognition/
3. pyttsx3 Library: https://pypi.org/project/pyttsx3/
4. PyAudio Library: https://pypi.org/project/PyAudio/

## 20. Project Folder Structure

```text
Voice_Assistant/
|
|-- assistant.py
|-- requirements.txt
|-- README.md
```

Create `requirements.txt` with:

```text
SpeechRecognition
pyttsx3
PyAudio
```

## 21. Expected Project Outcome

After successful implementation, the desktop assistant will listen to a user's voice, recognize supported commands, perform the requested operation, and respond through speech. The basic version supports opening Notepad, Calculator, Google, and YouTube, searching Google, announcing the current time, and exiting the assistant.
