# features/web_search.py
import webbrowser
import urllib.parse

def search_web(command):
    try:
        # Remove trigger words to extract the query
        trigger_words = ["search", "google", "find"]
        for word in trigger_words:
            command = command.replace(word, "")
        query = command.strip()

        if not query:
            return "What do you want me to search?"

        search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
        webbrowser.open(search_url)
        return f"Searching for {query} on Google."
    except Exception as e:
        return "Something went wrong while searching."
