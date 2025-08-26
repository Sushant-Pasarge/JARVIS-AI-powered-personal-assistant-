# Add helper functions as needed in future
def extract_city(command):
    # Example: "What's the weather in Delhi?"
    words = command.split()
    if "in" in words:
        idx = words.index("in")
        if idx + 1 < len(words):
            return words[idx + 1]
    return "Delhi"
