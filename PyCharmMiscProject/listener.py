import speech_recognition as sr
from speaker import speak

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Listening... Speak now")
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()

    except sr.UnknownValueError:
        speak("Sorry, I didn't understand that.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""
