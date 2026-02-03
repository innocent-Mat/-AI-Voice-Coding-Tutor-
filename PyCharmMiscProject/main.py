from speaker import speak
from listener import listen
from tutor import explain

speak("Welcome to the AI coding tutor.")
speak("Say loops, functions, object oriented programming, or exit.")

while True:
    command = listen()

    if command == "":
        continue

    if "exit" in command:
        speak("Goodbye. Happy coding.")
        break

    elif "loop" in command:
        explain("loops")

    elif "function" in command:
        explain("functions")

    elif "object" in command or "oop" in command:
        explain("oop")

    else:
        speak("Please say a valid topic.")
