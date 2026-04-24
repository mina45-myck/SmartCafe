from menuitem import MenuItem
from customer import Customer

coffee = MenuItem("Coffee", 3.5)
burger = MenuItem("Burger", 5.0)
pizza = MenuItem("Pizza", 8.0)

customer1 = Customer("Ali")

customer1.add_order_item(coffee)
customer1.add_order_item(burger)
customer1.add_order_item(pizza)

customer1.display_order()

customer1.checkout()