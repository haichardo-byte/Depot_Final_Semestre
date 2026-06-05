import os
import json
from datetime import datetime

def save_event(event):
    city = event["city"]
    path = f"data/city={city}"
    os.makedirs(path, exist_ok=True)

    file = f"{path}/events.jsonl"

    event["written_at"] = str(datetime.now())

    with open(file, "a") as f:
        f.write(json.dumps(event) + "\n")