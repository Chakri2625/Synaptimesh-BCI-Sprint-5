from datetime import datetime


def log_command(state, command):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open(
        "logs/history.log",
        "a"
    ) as file:

        file.write(
            f"[{timestamp}] "
            f"STATE={state} "
            f"COMMAND={command}\n"
        )