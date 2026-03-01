import pyttsx3
import datetime
import webbrowser

engine = pyttsx3.init()

print("Simple Assistant Started")
engine.say("I am your voice assistant")
engine.runAndWait()

while True:
    command = input("You: ").lower()

    if "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        print("Assistant: Current time is", current_time)
        engine.say("Current time is " + current_time)
        engine.runAndWait()

    elif "google" in command:
        webbrowser.open("https://www.google.com")
        engine.say("Opening Google")
        engine.runAndWait()

    elif "exit" in command:
        engine.say("Goodbye")
        engine.runAndWait()
        break

    else:
        print("Assistant: Command not recognized")
        engine.say("I did not understand")
        engine.runAndWait()