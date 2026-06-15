import subprocess
import os
import webbrowser


class PythonDomain:

    def execute(self, command):

        command = command.upper()

        # YouTube

        if command == "PUSH":

            webbrowser.open(
                "https://www.youtube.com"
            )

            return True, "YouTube Opened"

        elif command == "POP":

            os.system(
                "taskkill /f /im chrome.exe"
            )

            os.system(
                "taskkill /f /im msedge.exe"
            )

            return True, "Browser Closed"

        # Calculator

        elif command == "PULL":

            subprocess.Popen(
                "calc.exe"
            )

            return True, "Calculator Opened"

        elif command == "LIFT":

            os.system(
                "taskkill /f /im CalculatorApp.exe"
            )

            return True, "Calculator Closed"

        # Notepad

        elif command == "LEFT":

            subprocess.Popen(
                "notepad.exe"
            )

            return True, "Notepad Opened"

        elif command == "RIGHT":

            os.system(
                "taskkill /f /im notepad.exe"
            )

            return True, "Notepad Closed"

        return (
            False,
            f"Command '{command}' cannot be processed in PYTHON"
        )