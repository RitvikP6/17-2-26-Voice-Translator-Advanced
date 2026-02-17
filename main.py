import speech_recognition as sr
import pyttsx3
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print(" Speak now .....")
        audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"✅ You Said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            print(" 🤔 Could not Understand")
        except sr.RequestError as e:
            print(f" ❌ API Error: {e}")
    return ""

def respond_to_command(command):
    if "hello" in command:
        speak("Hi There! How can I help u today???")
        print("Hi There! How can I help u today???")
    elif "your name" in command:
        speak("My name is Jarvis !! I am your personal python voice assistant.")
        print("My name is Jarvis !! I am your personal python voice assistant.")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
        print(f"The time is {now}")
    elif "exit" or "stop" in command:
        speak("Bye!!!")
        print("Bye!!!")
        return False
    else:
        speak(" I'm not sure to help u with that")
        print(" I'm not sure to help u with that")
    return True

def main():
    speak("Voice Assistant ACtivated. Please say something!")
    print("Voice Assistant ACtivated. Please say something!")
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break

if __name__ == "__main__":
    main()