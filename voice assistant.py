import speech_recognition as sr
import pyttsx3

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except Exception:
        speak("Sorry, I could not understand.")
        return ""

# Main Program
speak("Hello! I am your voice assistant.")

while True:
    command = listen()

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "your name" in command:
        speak("I am a Python voice assistant.")

    elif "time" in command:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The time is {current_time}")

    elif "exit" in command or "bye" in command:
        speak("Goodbye!")
        break

    else:
        speak("Please try another command.")
