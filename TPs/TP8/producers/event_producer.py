import time

class EventProducer:
    def __init__(self, broker):
        self.broker = broker

    def publish(self, event_type, order):
        event = {
            "event_type": event_type,
            "order_id": order["order_id"],
            "city": order["city"],
            "courier_id": order["courier_id"],
            "zone": order["zone"],
            "amount": order["amount"],
            "items_count": order["items_count"],
            "event_time": time.time()
        }

        return self.broker.publish(order["city"], event)