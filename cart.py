from product01 import Product

class Cart:
    def __init__(self):
        self.cart_items = []
    
    def add_to_cart(self, product):
        self.cart_items.append(product)
        print(f"Dodato u korpu: {product.name}")
    
    def calculate_total(self):
        total = sum(item.price * item.quantity fot item in self.cart_items)
        return total
    
    def display_cart(self):
        if not self.cart_items:
            print("Korpa je prazna.")
            return
        print("Sadržaj korpe")
        for item in self.cart_items:
            item.display_info()
            print(f"Ukupno za naplatu: {self.calculate_total()}")