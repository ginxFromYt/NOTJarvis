import os

def run_command(command):
    if "open chrome" in command:
        os.system("start chrome")
        return "Opening Chrome"

    elif "open notepad" in command:
        os.system("notepad")
        return "Opening Notepad"

    elif "shutdown" in command:
        os.system("shutdown /s /t 1")
        return "Shutting down"

    return None