import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 155)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()
