import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

r = sr.Recognizer()
with sr.Microphone() as source:
    speak("Hey Butterfly! I'm listening 🎧")
    audio = r.listen(source)

try:
    command = r.recognize_google(audio).lower()
    print("You said:", command)
    if "time" in command:
        speak(f"The time is {datetime.datetime.now().strftime('%I:%M %p')}")
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube 📺")
    else:
        speak("Sorry, I didn’t get that.")
except:
    speak("Couldn't hear you properly 😅")
