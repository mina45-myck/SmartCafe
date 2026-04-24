class Order:

    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, name):
        self.items = [item for item in self.items if item.get_name() != name]

    def display_order(self):
        for item in self.items:
            item.display()

    def calculate_total(self):
        total = 0

        for item in self.items:
            total += item.get_price()

        return total