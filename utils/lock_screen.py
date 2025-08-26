import os
import platform

def lock_screen():
    current_os = platform.system()

    if current_os == "Windows":
        os.system("rundll32.exe user32.dll,LockWorkStation")
    elif current_os == "Linux":
        os.system("gnome-screensaver-command -l")  # May vary
    elif current_os == "Darwin":  # macOS
        os.system("/System/Library/CoreServices/'Menu Extras'/User.menu/Contents/Resources/CGSession -suspend")
    else:
        print("Lock screen not supported on this OS.")
