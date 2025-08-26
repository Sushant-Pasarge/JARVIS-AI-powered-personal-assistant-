# import os
# import re
# from core.text_to_speech import speak
# from core.groq_module import get_groq_response  # Using AI to generate code

# # Base folder where programs will be created
# BASE_PATH = "C:\\JarvisPrograms"  # Change this if needed

# def create_program_from_command(command: str) -> str:
#     """
#     Creates a program file based on voice command with AI-generated code.
#     Example: "Create a Python program called hello that prints hello world"
#     """

#     # Detect language
#     if "python" in command:
#         lang = "python"
#         extension = ".py"
#     elif "html" in command:
#         lang = "html"
#         extension = ".html"
#     else:
#         return "I can only create Python or HTML programs for now."

#     # Extract program name
#     match = re.search(r"called\s+(\w+)", command)
#     if not match:
#         return "Please tell me the program name after 'called'."
#     program_name = match.group(1)

#     # Extract content (everything after 'that')
#     content_match = re.search(r"that\s+(.+)", command)
#     if content_match:
#         user_content = content_match.group(1)
#     else:
#         user_content = "print('Hello World')" if lang == "python" else "<h1>Hello World</h1>"

#     # Ask AI to generate code
#     prompt = f"Write a complete {lang} program to {user_content}. Include necessary imports if needed."
#     ai_code = get_groq_response(prompt)  # This uses your Groq/OpenAI module

#     # Ensure base folder exists
#     os.makedirs(BASE_PATH, exist_ok=True)

#     # Create file path
#     file_path = os.path.join(BASE_PATH, program_name + extension)

#     # Save code to file
#     with open(file_path, "w", encoding="utf-8") as f:
#         f.write(ai_code)

#     # Open the folder in VS Code
#     os.system(f'code "{BASE_PATH}"')

#     speak(f"{lang.capitalize()} program {program_name}{extension} created successfully using AI.")
#     return f"Program created at {file_path}"


import os
import subprocess
import shutil
import re
from core.groq_module import get_groq_response
from core.text_to_speech import speak

PROGRAMS_FOLDER = r"C:\JarvisPrograms"

if not os.path.exists(PROGRAMS_FOLDER):
    os.makedirs(PROGRAMS_FOLDER)

PYTHON_PATH = shutil.which("python") or shutil.which("python3")
VSCODE_PATH = shutil.which("code")

def extract_code_from_response(response: str):
    """Extract only the Python code from AI response."""
    code_blocks = re.findall(r"```(?:python)?(.*?)```", response, re.DOTALL)
    if code_blocks:
        return code_blocks[0].strip()

    # Fallback: find where Python-like code starts
    lines = response.splitlines()
    code_start = next((i for i, line in enumerate(lines) if line.strip().startswith(("def ", "print", "import"))), 0)
    return "\n".join(lines[code_start:]).strip()

def run_program(file_path):
    """Run the program and return stdout, stderr, and exit code."""
    if not PYTHON_PATH:
        return "", "Python not found on this system", 1

    process = subprocess.Popen([PYTHON_PATH, file_path],
                               stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE,
                               text=True)
    stdout, stderr = process.communicate()
    return stdout, stderr, process.returncode

def auto_fix_code(file_path, error_msg):
    """Ask AI to fix the code based on error message."""
    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    prompt = f"Fix the following Python code so it runs without errors:\n\n{code}\n\nError:\n{error_msg}\n\nReturn only corrected code."
    response = get_groq_response(prompt)
    fixed_code = extract_code_from_response(response)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(fixed_code)

    return fixed_code

def create_program_from_command(command):
    try:
        speak("Creating your program, please wait.")

        # Extract program name
        program_name = "program"
        if "called" in command:
            program_name = command.split("called")[-1].strip().split()[0]
        elif "name" in command:
            program_name = command.split("name")[-1].strip().split()[0]

        file_path = os.path.join(PROGRAMS_FOLDER, f"{program_name}.py")

        # Force AI to output only Python code
        prompt = f"Write only the Python code for: {command}. No explanations, only code."
        response = get_groq_response(prompt)

        # Extract clean code
        code = extract_code_from_response(response)

        # Save clean Python code
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)

        speak(f"Program {program_name} created successfully.")

        # Open in VS Code if available
        if VSCODE_PATH:
            subprocess.Popen([VSCODE_PATH, file_path], shell=True)

        # Run and auto-fix on error
        for attempt in range(3):  # Try fixing up to 3 times
            stdout, stderr, code_exit = run_program(file_path)

            if code_exit == 0:  # Success
                speak(f"Program {program_name} executed successfully.")
                return stdout or "Program ran successfully."

            if "SyntaxError" in stderr or "IndentationError" in stderr:
                speak("I found an error, trying to fix it...")
                auto_fix_code(file_path, stderr)
            else:
                speak("Runtime error detected, attempting to fix...")
                auto_fix_code(file_path, stderr)

        speak("I tried but couldn't fix all errors automatically.")
        return f"Program {program_name} created but needs manual debugging."

    except Exception as e:
        speak("Sorry, I failed to create the program.")
        return str(e)



