import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "test_data"


def load_users():
    with open(DATA_DIR / "users.json") as f:
        return json.load(f)