import json
from datetime import datetime

def current_timestamp():
    return datetime.now().isoformat()

def normalize_score(score, min_val=0, max_val=1):
    return max(min(score, max_val), min_val)

def list_to_string(items):
    return ", ".join(items)

def save_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)
