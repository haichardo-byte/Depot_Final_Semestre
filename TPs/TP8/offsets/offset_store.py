import json
import os

class OffsetStore:
    def __init__(self, file="offsets/offsets.json"):
        self.file = file
        self.data = self.load()

    def load(self):
        if not os.path.exists(self.file):
            return {"A": {}, "B": {}}
        return json.load(open(self.file, "r"))

    def get(self, consumer, partition):
        return self.data.get(consumer, {}).get(str(partition), 0)

    def update(self, consumer, partition, offset):
        self.data.setdefault(consumer, {})
        self.data[consumer][str(partition)] = offset
        self.save()

    def save(self):
        os.makedirs("offsets", exist_ok=True)
        json.dump(self.data, open(self.file, "w"), indent=2)