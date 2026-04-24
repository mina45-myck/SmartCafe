from order import Order

class Customer:

    def __init__(self, name):
        self.name = name
        self.order = Order()

    def add_order_item(self, item):
        self.order.add_item(item)

    def remove_order_item(self, name):
        self.order.remove_item(name)

    def display_order(self):
        print(f"\nOrder for {self.name}:\n")
        self.order.display_order()

    def checkout(self):
        total = self.order.calculate_total()
        print(f"\nTotal Bill = ${total}")