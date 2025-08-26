import webbrowser
import urllib.parse

def search_youtube(command):
    try:
        # Remove keywords like "search", "on", "youtube"
        for word in ["search", "youtube", "on", "for"]:
            command = command.replace(word, "")
        query = command.strip()

        if not query:
            return "What should I search on YouTube?"

        url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
        webbrowser.open(url)
        return f"Searching YouTube for {query}"
    except Exception as e:
        return f"Failed to search YouTube. Error: {e}"
