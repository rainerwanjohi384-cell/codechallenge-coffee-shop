# classes/coffee.py
from classes.order import Order
from classes.customer import Customer

class Coffee:
    all = []

    def __init__(self, name):
        if not isinstance(name, str):
            raise Exception("Coffee name must be a string")
        if len(name.strip()) < 3:
            raise Exception("Coffee name must be at least 3 characters")
        self._name = name.strip()
        Coffee.all.append(self)

    @property
    def name(self):
        return self._name

    # ----- Relationships -----
    def orders(self):
        return [order for order in Order.all if order.coffee == self]

    def customers(self):
        return list({order.customer for order in self.orders()})

    # ----- Aggregate / Association -----
    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        coffee_orders = self.orders()
        if not coffee_orders:
            return 0
        total = sum(o.price for o in coffee_orders)
        return total / len(coffee_orders)