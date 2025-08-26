import pyautogui
import datetime
import os

def take_screenshot():
    # Generate timestamp for unique filename
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    # Get system's Pictures directory and make a subfolder
    screenshot_dir = os.path.join(os.path.expanduser("~"), "Pictures", "JARVIS_Screenshots")
    os.makedirs(screenshot_dir, exist_ok=True)

    # Build full file path
    filepath = os.path.join(screenshot_dir, f"screenshot_{timestamp}.png")

    # Capture and save screenshot
    screenshot = pyautogui.screenshot()
    screenshot.save(filepath)

    return filepath
