# classes/customer.py
from classes.order import Order
from classes.coffee import Coffee

class Customer:
    all = []

    def __init__(self, name):
        if not isinstance(name, str):
            raise Exception("Name must be a string")
        if not (1 <= len(name.strip()) <= 15):
            raise Exception("Name must be 1-15 characters")
        self._name = name.strip()
        Customer.all.append(self)

    @property
    def name(self):
        return self._name

    # ----- Relationships -----
    def orders(self):
        return [order for order in Order.all if order.customer is self]

    def coffees(self):
        return list({order.coffee for order in self.orders()})

    # ----- Aggregate / Association -----
    def create_order(self, coffee, price):
        return Order(self, coffee, price)

    # ----- Class method -----
    @classmethod
    def most_aficionado(cls, coffee):
        relevant_orders = [o for o in Order.all if o.coffee == coffee]
        if not relevant_orders:
            return None

        customer_totals = {}
        for order in relevant_orders:
            customer_totals[order.customer] = customer_totals.get(order.customer, 0) + order.price

        return max(customer_totals, key=customer_totals.get)
