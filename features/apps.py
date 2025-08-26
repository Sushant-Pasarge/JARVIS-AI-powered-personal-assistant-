# # features/apps.py

# import os
# import subprocess
# import webbrowser

# def open_app(app_name):
#     try:
#         app_name = app_name.lower()

#         # Local apps
#         if "notepad" in app_name:
#             subprocess.Popen(["notepad.exe"])
#             return "Opening Notepad."

#         elif "chrome" in app_name:
#             chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"  # Adjust path if different
#             subprocess.Popen([chrome_path])
#             return "Opening Chrome."

#         elif "vs code" in app_name or "vscode" in app_name:
#             subprocess.Popen(["code"])
#             return "Opening Visual Studio Code."

#         # Websites
#         elif "youtube" in app_name:
#             webbrowser.open("https://youtube.com")
#             return "Opening YouTube."

#         elif "internshala" in app_name:
#             webbrowser.open("https://internshala.com")
#             return "Opening Internshala."

#         elif "linkedin" in app_name:
#             webbrowser.open("https://www.linkedin.com")
#             return "Opening LinkedIn."

#         elif "whatsapp" in app_name:
#             webbrowser.open("https://web.whatsapp.com")
#             return "Opening WhatsApp."

#         else:
#             return "I don't know how to open that app or website yet."

#     except Exception as e:
#         return f"Failed to open app. Error: {e}"


import webbrowser

def open_app(command):
    try:
        command = command.lower()

        # Direct website matches
        website_mappings = {
            "whatsapp": "https://web.whatsapp.com",
            "linkedin": "https://www.linkedin.com",
            "internshala": "https://internshala.com",
            "youtube": "https://youtube.com",
            "google": "https://www.google.com",
            "github": "https://github.com",
            "nyka" : "www.nykaa.com"
        }

        # Check for known sites
        for key in website_mappings:
            if key in command:
                webbrowser.open(website_mappings[key])
                return f"Opening {key.title()}"

        # Generic handling for anything like "open xyz.com"
        words = command.split()
        for word in words:
            if "." in word and not word.startswith("http"):
                webbrowser.open(f"https://{word}")
                return f"Opening {word}"

        return "I couldn't find a website to open."

    except Exception as e:
        return f"Failed to open website. Error: {e}"

