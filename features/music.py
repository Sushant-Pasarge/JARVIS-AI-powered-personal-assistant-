# features/music.py

import pywhatkit

def play_music_from_youtube(query=None):
    try:
        if not query:
            return "Please specify a song to play."

        pywhatkit.playonyt(query)
        return f"Playing '{query}' on YouTube..."
    except Exception as e:
        return f"Failed to play music from YouTube. Error: {e}"
