import json


def load_commands():
    with open("commands.json", "r") as file:
        return json.load(file)