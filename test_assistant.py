"""
Quick Test Script for Voice Assistant
Run this to check if all components are working correctly.
"""

print("=" * 50)
print("   Voice Assistant - Component Test")
print("=" * 50)

# ── Test 1: SpeechRecognition ─────────────────
print("\n[1/4] Testing SpeechRecognition...")
try:
    import speech_recognition as sr
    print("      PASS - SpeechRecognition", sr.__version__)
except ImportError as e:
    print("      FAIL -", e)

# ── Test 2: pyttsx3 (Text-to-Speech) ─────────
print("\n[2/4] Testing pyttsx3 (Text-to-Speech)...")
try:
    import pyttsx3
    engine = pyttsx3.init()
    engine.say("Voice assistant test successful. Text to speech is working.")
    engine.runAndWait()
    print("      PASS - pyttsx3 is working. Did you hear the voice?")
except Exception as e:
    print("      FAIL -", e)

# ── Test 3: PyAudio (Microphone) ──────────────
print("\n[3/4] Testing PyAudio (Microphone)...")
try:
    import pyaudio
    p = pyaudio.PyAudio()
    mic_count = p.get_device_count()
    print(f"      PASS - PyAudio found {mic_count} audio device(s).")
    # List available microphones
    print("      Available devices:")
    for i in range(mic_count):
        info = p.get_device_info_by_index(i)
        if info.get('maxInputChannels', 0) > 0:
            print(f"        Mic [{i}]: {info['name']}")
    p.terminate()
except Exception as e:
    print("      FAIL -", e)

# ── Test 4: Microphone Live Test ──────────────
print("\n[4/4] Testing Microphone (Live Recording)...")
try:
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("      Speak something now (you have 5 seconds)...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
    print("      Audio captured! Sending to Google for recognition...")
    text = recognizer.recognize_google(audio)
    print(f"      PASS - Google heard: '{text}'")
except sr.WaitTimeoutError:
    print("      FAIL - No speech detected within 5 seconds. Check your microphone.")
except sr.UnknownValueError:
    print("      PARTIAL - Audio captured but speech unclear. Try speaking louder.")
except sr.RequestError:
    print("      FAIL - Could not connect to Google. Check internet connection.")
except Exception as e:
    print("      FAIL -", e)

print("\n" + "=" * 50)
print("   Test Complete!")
print("   If all passed, run:  python assistant.py")
print("=" * 50)
