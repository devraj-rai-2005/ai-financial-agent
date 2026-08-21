import json
import os

MEMORY_FILE = "investor_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}

    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=4)


def update_profile(symbol, report):
    memory = load_memory()

    memory[symbol] = {
        "last_report": report,
        "updated_at": "latest"
    }

    save_memory(memory)