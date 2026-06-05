from dataclasses import dataclass
import json
import time

@dataclass
class OrderEvent:
    event_type: str
    order_id: str
    city: str
    courier_id: str
    event_time: float

    def to_json(self):
        return json.dumps(self.__dict__)