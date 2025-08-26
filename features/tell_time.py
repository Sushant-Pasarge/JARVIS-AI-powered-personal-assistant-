# features/tell_time.py

from datetime import datetime

def tell_time():
    now = datetime.now()
    return now.strftime("It's %I:%M %p on %A, %B %d, %Y.")
