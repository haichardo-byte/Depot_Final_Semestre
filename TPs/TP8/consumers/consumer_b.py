import time
from storage.partitioned_store import save_event
from offsets.offset_store import OffsetStore

class ConsumerB:
    def __init__(self, broker):
        self.broker = broker
        self.store = OffsetStore()

        self.stats = {
            "deliveries": 0,
            "failed": 0,
            "cancelled": 0,
            "by_courier": {}
        }

    def process(self):
        while True:
            for p in range(3):
                offset = self.store.get("B", p)
                messages = self.broker.consume(p, offset)

                for i, msg in enumerate(messages):
                    event = msg["value"]

                    print("[B]", event)

                    courier = event["courier_id"]
                    self.stats["by_courier"][courier] = self.stats["by_courier"].get(courier, 0) + 1

                    save_event(event)

                    self.store.update("B", p, offset + i + 1)

            time.sleep(1)