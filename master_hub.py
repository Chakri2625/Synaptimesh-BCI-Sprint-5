from config_loader import load_commands
from logger import log_command

from domains.python_domain import PythonDomain
from domains.embedded_domain import EmbeddedDomain
from domains.mobile_domain import MobileDomain
from domains.iot_domain import IoTDomain


class MasterHub:

    def __init__(self):

        self.current_state = "NEUTRAL"

        self.command_map = load_commands()

        self.domains = {
            "PYTHON": PythonDomain(),
            "EMBEDDED": EmbeddedDomain(),
            "MOBILE": MobileDomain(),
            "IOT": IoTDomain()
        }

    def process_command(self, command):

        command = command.upper()

        # Log every command
        log_command(
            self.current_state,
            command
        )

        current_rules = self.command_map.get(
            self.current_state,
            {}
        )

        # Domain Selection Commands
        if command in current_rules:

            old_state = self.current_state

            next_state = current_rules[command]

            self.current_state = next_state

            message = (
                f"State Changed : "
                f"{old_state} → {next_state}"
            )

            print(f"\n{message}")

            return True, message

        # Domain Internal Commands
        if self.current_state != "NEUTRAL":

            domain = self.domains.get(
                self.current_state
            )

            if domain:

                success, message = domain.execute(
                    command
                )

                print(f"\n{message}")

                return success, message

            return (
                False,
                f"Command '{command}' cannot be processed in {self.current_state}"
            )

        # Invalid command in neutral state
        message = (
            f"Command '{command}' "
            f"cannot be processed in "
            f"NEUTRAL"
        )

        print(f"\n{message}")

        return False, message

    def show_state(self):

        print("\n")
        print("=" * 45)
        print("                MASTER HUB")
        print("=" * 45)

        print(f"\nCurrent State : {self.current_state}")
        print("System Status : ACTIVE")

        print("\nAvailable Commands:\n")

        if self.current_state == "NEUTRAL":

            print("PUSH  -> PYTHON")
            print("LIFT  -> EMBEDDED")
            print("RIGHT -> MOBILE")
            print("LEFT  -> IOT")

        elif self.current_state == "PYTHON":

            print("OPEN_CALC")
            print("CLOSE_CALC")

            print("OPEN_NOTEPAD")
            print("CLOSE_NOTEPAD")

            print("OPEN_YOUTUBE")
            print("CLOSE_YOUTUBE")

            print("DROP -> Return to NEUTRAL")

        else:

            print("DROP -> Return to NEUTRAL")

        print("\n" + "=" * 45)