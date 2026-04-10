class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    
    def display_info(self):
        print(f"Proizvod: {self.name}, cijena: {self.price}, količina: {self.quantity}")
    
    def update_quantity(self, amount):
        if self.quantity + amount >= 0:
            self.quantity += amount
            print(f"Nova količina za {self.name}: {self.quantity}")
        else:
            print("Greška: Količina ne može biti negativna.")