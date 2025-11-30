# classes/order.py
from classes.customer import Customer
from classes.coffee import Coffee

class Order:
    all = []

    def __init__(self, customer, coffee, price):
        if not isinstance(customer, Customer):
            raise Exception("Customer must be a Customer instance")
        if not isinstance(coffee, Coffee):
            raise Exception("Coffee must be a Coffee instance")
        if not isinstance(price, (int, float)):
            raise Exception("Price must be a number")
        if not (1.0 <= price <= 10.0):
            raise Exception("Price must be between 1.0 and 10.0")

        self._customer = customer
        self._coffee = coffee
        self._price = float(price)

        Order.all.append(self)

    @property
    def customer(self):
        return self._customer

    @property
    def coffee(self):
        return self._coffee

    @property
    def price(self):
        return self._price
