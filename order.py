from datetime import datetime

class Order:
    def __init__(self, order_id, customer, details, timestamp=None):
        self.order_id = order_id
        self.customer = customer
        self.details = details
        self.timestamp = timestamp if timestamp else datetime.now()

    def __repr__(self):
        return f"Order({self.order_id}, {self.customer}, {self.details}, {self.timestamp})"
