# features/calculator.py
import re

def calculate(command):
    try:
        # Remove unnecessary words
        command = command.lower().replace("calculate", "").replace("what is", "").strip()

        # Evaluate simple math expressions
        expression = re.sub(r"[^\d\.\+\-\*/\(\)\s]", "", command)  # keep only numbers and operators
        result = eval(expression)

        return f"The result is {result}"
    except Exception as e:
        return "Sorry, I couldn't calculate that. Please try a valid math expression."
