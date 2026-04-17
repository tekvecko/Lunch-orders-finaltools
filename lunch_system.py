# Lunch System

class LunchSystem:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)
        return f'Order for {order} added.'

    def get_orders(self):
        return self.orders

# Example usage
lunch_system = LunchSystem()
lunch_system.add_order('Pizza')
lunch_system.add_order('Salad')
print(lunch_system.get_orders())
