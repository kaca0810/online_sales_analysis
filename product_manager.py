from product01 import Product

class ProductManager:
    def __init__(self):
        self.products = []
    
    def add_product(self, product):
        self.products.append(product)
        print(f"Proizvod {product.name} je uspješno dodat.")
    
    def display_all_products(self):
        if not self.products:
            print("Inventar je prazan")
            return
        print("\n ---Lista svih proizvoda---")
        for p in self.products:
            p.display_info()
    
    def total_inventory_value(self):
        total = sum(p.price * p.quantity for p in self.products)
        print(f"Ukupna vrijednost cijelokupnog inventara: {total}")
        return total
    
    def remove_product(self):
        original_count = [p for p in self.products if p.name != product.name]

        if len(self.products) < original_count:
            print(f"Proizvod {product.name} je ukolnjen.")
        else:
            print(f"Proivod {product.name} nije pronađen.")