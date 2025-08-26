import json
import os

REMINDER_FILE = "data/reminders.json"

def load_reminders():
    if not os.path.exists(REMINDER_FILE):
        return []
    with open(REMINDER_FILE, "r") as f:
        return json.load(f)

def save_reminders(reminders):
    with open(REMINDER_FILE, "w") as f:
        json.dump(reminders, f, indent=2)

def add_reminder(command):
    reminders = load_reminders()
    # extract message after "remember" (basic logic)
    if "remember" in command:
        message = command.split("remember")[-1].strip()
        reminders.append(message)
        save_reminders(reminders)
        return f"Got it. I'll remember that you said: {message}"
    return "What should I remember?"

def get_reminders():
    reminders = load_reminders()
    if reminders:
        return "Here are your reminders:\n" + "\n".join(f"- {r}" for r in reminders)
    return "You have no reminders."
