class CashRegister:
    def __init__(self, discount=0):
        self.discount = float(discount)
        self.total = 0.0
        self.items = []
        self._history = [] 

    def add_item(self, title, price, quantity=1):
        price = float(price)
        quantity = int(quantity)
        total_price = price * quantity
        
        for _ in range(quantity):
            self.items.append(title)
            
        self.total += total_price
        self._history.append({'quantity': quantity, 'total_price': total_price})

    def apply_discount(self):
        if self.discount > 0:
            factor = self.discount if self.discount < 1 else (self.discount / 100.0)
            self.total -= (self.total * factor)
            formatted_total = int(self.total) if self.total.is_integer() else round(self.total, 2)
            print(f"After the discount, the total comes to ${formatted_total}.")
        else:
            print("There is no discount to apply.")

    def void_last_transaction(self):
        if self._history:
            last_batch = self._history.pop()
            qty_to_remove = last_batch['quantity']
            price_to_subtract = last_batch['total_price']
            
            for _ in range(qty_to_remove):
                if self.items:
                    self.items.pop()
                    
            self.total -= price_to_subtract
            
            if not self.items or self.total < 0.01:
                self.total = 0.0
