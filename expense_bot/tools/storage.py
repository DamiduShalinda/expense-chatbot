import json
import os
from typing import Dict, Any

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "data", "db.json")
DB_PATH = os.path.abspath(DB_PATH)

# Initialize DB if missing
if not os.path.exists(DB_PATH):
    with open(DB_PATH, "w") as f:
        json.dump({"accounts": [], "transactions": []}, f, indent=2)


def load_db() -> Dict[str, Any]:
    with open(DB_PATH, "r") as f:
        return json.load(f)


def save_db(data: Dict[str, Any]):
    with open(DB_PATH, "w") as f:
        json.dump(data, f, indent=2)
