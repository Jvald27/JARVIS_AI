import pyttsx3

engine = pyttsx3.init()
print("Testing audio...")
engine.say("Hello sir. My audio systems are fully operational.")
engine.runAndWait()