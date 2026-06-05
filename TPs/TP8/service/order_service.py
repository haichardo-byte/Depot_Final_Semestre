import datetime

class OrderService:
    def __init__(self, broker, producer):
        self.broker = broker
        self.producer = producer
        self.counter = 0

    def generate_id(self):
        self.counter += 1
        date = datetime.datetime.now().strftime("%Y%m%d")
        return f"ORD-{date}-{self.counter:04d}"

    def publish_order(self, order):
        order["order_id"] = self.generate_id()

        result = self.producer.publish("order_created", order)
        return {
            "status": "success",
            "order_id": order["order_id"],
            "partition": result[0],
            "offset": result[1]
        }