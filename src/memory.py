import json
import os

# get project root directory (cs_bot1)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# absolute path to memory file
MEMORY_FILE = os.path.join(BASE_DIR, "data", "memory.json")


def load_memory():

    # ensure data folder exists
    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)

    # create file if not exists
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w") as f:
            json.dump({}, f)

    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(memory):

    os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)

    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)


def get_user_memory(user_id):

    memory = load_memory()

    return memory.get(user_id, [])


def add_memory(user_id, question, answer):

    important_words = [
        "error",
        "issue",
        "problem",
        "not working",
        "failed",
        "unable",
        "cannot",
        "can't",
        "not turning on",
        "not connecting"
    ]

    # check if message is important
    if not any(word in question.lower() for word in important_words):
        return   # skip storing small talk

    memory = load_memory()

    if user_id not in memory:
        memory[user_id] = []

    memory[user_id].append({
        "question": question,
        "answer": answer
    })

    # keep last 5 important interactions only
    memory[user_id] = memory[user_id][-5:]

    save_memory(memory)