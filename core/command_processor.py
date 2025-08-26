import re
import platform
import os

from core.text_to_speech import speak, stop_speaking
from core.groq_module import get_groq_response
from core.listener import listen

from features.tell_time import tell_time
from features.weather import get_weather
from features.jokes import get_joke
from features.reminders import add_reminder, get_reminders
from features.music import play_music_from_youtube
from features.apps import open_app
from features.calculator import calculate
from features.web_search import search_web
from features.youtube_search import search_youtube
from features.news_reader import get_latest_news
from utils.lock_screen import lock_screen
from utils.screenshot import take_screenshot

from features.code_creator import create_program_from_command


def shutdown_system():
    speak("Are you sure you want to shut down the system? Say yes or no.")
    confirmation = listen()
    if "yes" in confirmation:
        speak("Shutting down in 5 seconds.")
        if platform.system() == "Windows":
            os.system("shutdown /s /t 5")
        else:
            os.system("shutdown -h +0")
    else:
        speak("Shutdown cancelled.")

def restart_system():
    speak("Are you sure you want to restart the system? Say yes or no.")
    confirmation = listen()
    if "yes" in confirmation:
        speak("Restarting in 5 seconds.")
        if platform.system() == "Windows":
            os.system("shutdown /r /t 5")
        else:
            os.system("shutdown -r +0")
    else:
        speak("Restart cancelled.")

def cancel_shutdown():
    if platform.system() == "Windows":
        os.system("shutdown /a")
    speak("Shutdown cancelled successfully.")

def schedule_shutdown(minutes):
    speak(f"Scheduling shutdown in {minutes} minutes.")
    if platform.system() == "Windows":
        os.system(f"shutdown /s /t {int(minutes)*60}")
    else:
        os.system(f"shutdown -h +{int(minutes)}")

def process_command(command: str) -> str:
    command = command.lower().strip()

    if command in ["stop", "shut up", "silence"]:
        stop_speaking()
        return "Speech stopped."

    elif "lock screen" in command or "lock my screen" in command:
        speak("Locking your screen now.")
        lock_screen()
        return "Screen locked."

    elif "screenshot" in command or "take screenshot" in command:
        filepath = take_screenshot()
        speak("Screenshot taken and saved.")
        return f"Screenshot saved at {filepath}"

    elif "calculate" in command or "what is" in command:
        return calculate(command)

    elif "news" in command or "headlines" in command:
        keyword = None
        match = re.search(r"(news|headlines).*?(about|on)\s+(.+)", command)
        if match:
            keyword = match.group(3).strip()
        news = get_latest_news(keyword=keyword)
        speak(news)
        return news

    elif "search" in command or "google" in command:
        return search_web(command)

    elif "youtube" in command and "search" in command:
        return search_youtube(command)

    elif "time" in command or "date" in command:
        return tell_time()

    elif "weather" in command or "forecast" in command:
        return get_weather(command)

    elif "joke" in command:
        return get_joke()

    elif "remember" in command:
        return add_reminder(command)

    elif "reminders" in command:
        return get_reminders()

    elif "play" in command:
        song_name = command.replace("play", "").replace("music", "").strip()
        if not song_name:
            song_name = "lofi music"
        return play_music_from_youtube(song_name)

    elif "open" in command or "launch" in command:
        return open_app(command)

    elif "shutdown" in command and "cancel" not in command:
        shutdown_system()
        return ""

    elif "restart" in command or "reboot" in command:
        restart_system()
        return ""

    elif "cancel shutdown" in command:
        cancel_shutdown()
        return "Shutdown has been cancelled."
    
    elif "create" in command and "program" in command:
        return create_program_from_command(command)
    
    

    elif "schedule shutdown" in command:
        match = re.search(r"\d+", command)
        if match:
            minutes = int(match.group())
            schedule_shutdown(minutes)
            return f"Shutdown scheduled in {minutes} minutes."
        else:
            return "Please specify time in minutes to schedule shutdown."

    else:
        return get_groq_response(command)



 