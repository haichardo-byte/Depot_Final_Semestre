from dataclasses import dataclass
import json

ALLOWED_CITIES = ["Fes", "Casablanca", "Rabat", "Marrakech", "Tanger"]

@dataclass
class Order:
    customer_id: str
    city: str
    zone: str
    courier_id: str
    amount: float
    items_count: int
    status: str
    order_id: str = None

    def validate(self):
        if not self.customer_id:
            raise ValueError("customer_id manquant")

        if self.city not in ALLOWED_CITIES:
            raise ValueError("ville inconnue")

        if self.amount <= 0:
            raise ValueError("amount invalide")

        if self.items_count <= 0:
            raise ValueError("items_count invalide")

        return True

    def to_json(self):
        return json.dumps(self.__dict__)

    @staticmethod
    def from_dict(d):
        return Order(**d)