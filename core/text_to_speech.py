 
import pyttsx3

engine = pyttsx3.init()

def speak(text):
    print(f"JARVIS: {text}")
    try:
        engine.say(text)
        engine.runAndWait()
    except RuntimeError as e:
        print("Speech engine error:", e)

def stop_speaking():
    engine.stop()




