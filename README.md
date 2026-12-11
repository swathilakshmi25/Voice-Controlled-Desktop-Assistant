# 🎙️ Voice Controlled Desktop Assistant

A Python-based voice assistant that lets you control your desktop using voice commands.

---

## 📦 Installation

**Step 1:** Make sure Python 3.10+ is installed:
```bash
python --version
```

**Step 2:** Install required libraries:
```bash
pip install SpeechRecognition pyttsx3 PyAudio
```

> ⚠️ **If PyAudio fails on Windows**, install it manually:
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

---

## ▶️ How to Run

```bash
python assistant.py
```

Then **speak clearly** into your microphone!

---

## 🗣️ Supported Voice Commands

| Category | Command Examples |
|---|---|
| **Apps** | "Open Notepad", "Open Calculator", "Open Paint", "Open File Explorer", "Open CMD" |
| **Websites** | "Open YouTube", "Open Gmail", "Open GitHub", "Open Wikipedia", "Open Maps" |
| **Search** | "Search for Python tutorials", "YouTube search lo-fi music", "Wikipedia search Albert Einstein" |
| **Time & Date** | "What is the time?", "What is today's date?", "What day is it?" |
| **Assistant** | "Hello", "How are you?", "What can you do?", "Thank you" |
| **Exit** | "Exit", "Stop", "Quit", "Bye" |

---

## 📁 Project Structure

```
Voice_recoganization/
├── assistant.py        ← Main program
├── requirements.txt    ← Python dependencies
└── README.md           ← This file
```

---

## ⚙️ Requirements

- Python 3.10 or later
- Windows 10/11
- Microphone
- Internet connection (for Google Speech Recognition)

---

## 📚 Libraries Used

| Library | Purpose |
|---|---|
| `SpeechRecognition` | Converts voice to text |
| `PyAudio` | Captures microphone input |
| `pyttsx3` | Text-to-speech responses |
| `webbrowser` | Opens websites |
| `os` | Launches desktop applications |
