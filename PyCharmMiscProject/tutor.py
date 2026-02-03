from speaker import speak
from lessons import LESSONS
import time

def explain(topic):
    lesson = LESSONS.get(topic)

    if not lesson:
        speak("I don't have that lesson yet.")
        return

    speak(f"Topic: {lesson['title']}")
    time.sleep(0.5)

    speak(lesson["explanation"])
    time.sleep(0.5)

    speak("Here is an example.")
    speak(lesson["example"])
