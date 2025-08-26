
import sys
import os
# from features.news_reader import get_latest_news
# Ensure project directory is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.speech_recognition import listen_to_microphone
from core.text_to_speech import speak
from core.command_processor import process_command
# print(get_latest_news())

def main():
    speak("Hello! I am JARVIS. How can I help you?")

    while True:
        command = listen_to_microphone()
        if command:
            response = process_command(command)

            if response == "exit_jarvis":
                speak("Goodbye! Shutting down.")
                break

            speak(response)

if __name__ == "__main__":
    main()




 