import threading
import time

from broker.mini_broker import MiniBroker
from producers.event_producer import EventProducer
from service.order_service import OrderService
from consumers.consumer_a import ConsumerA
from consumers.consumer_b import ConsumerB
from dashboard.dashboard import Dashboard   

broker = MiniBroker(3)
producer = EventProducer(broker)
service = OrderService(broker, producer)

consumer_a = ConsumerA(broker)
consumer_b = ConsumerB(broker)

# START CONSUMERS
threading.Thread(target=consumer_a.process, daemon=True).start()
threading.Thread(target=consumer_b.process, daemon=True).start()

# START DASHBOARD
dashboard = Dashboard(consumer_a, consumer_b)
threading.Thread(target=dashboard.run, daemon=True).start()

# TEST ORDERS
orders = [
    {"customer_id":"CUST-101","city":"Fes","zone":"Saiss","courier_id":"CRR-07","amount":245.00,"items_count":2,"status":"created"},
    {"customer_id":"CUST-204","city":"Casablanca","zone":"Maarif","courier_id":"CRR-12","amount":890.50,"items_count":5,"status":"dispatched"},
    {"customer_id":"CUST-315","city":"Rabat","zone":"Agdal","courier_id":"CRR-03","amount":120.00,"items_count":1,"status":"delivered"},
    {"customer_id":"CUST-417","city":"Fes","zone":"Narjiss","courier_id":"CRR-07","amount":550.00,"items_count":3,"status":"failed"},
    {"customer_id":"CUST-523","city":"Marrakech","zone":"Guéliz","courier_id":"CRR-19","amount":175.00,"items_count":1,"status":"cancelled"},
]

for o in orders:
    o["order_id"] = service.generate_id()
    service.publish_order(o)
    time.sleep(0.5)

print("\nSystem running...\n")

while True:
    time.sleep(10)