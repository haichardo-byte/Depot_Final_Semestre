import time
from storage.partitioned_store import save_event
from offsets.offset_store import OffsetStore

class ConsumerA:
    def __init__(self, broker):
        self.broker = broker
        self.store = OffsetStore()

        self.stats = {
            "created": 0,
            "delivered": 0,
            "failed": 0,
            "cancelled": 0,
            "by_city": {}
        }

    def process(self):
        while True:
            for p in range(3):
                offset = self.store.get("A", p)
                messages = self.broker.consume(p, offset)

                for i, msg in enumerate(messages):
                    event = msg["value"]

                    print("[A]", event)

                    # stats
                    self.stats[event["event_type"]] = self.stats.get(event["event_type"], 0) + 1
                    city = event["city"]
                    self.stats["by_city"][city] = self.stats["by_city"].get(city, 0) + 1

                    save_event(event)

                    self.store.update("A", p, offset + i + 1)

            time.sleep(1)