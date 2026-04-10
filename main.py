from product01 import Product
from product_manager import ProductManager

manager = ProductManager()

p1 = Product("Sok", 150, 10)
p2 = Product("Kafa", 400, 5)
p3 = Product("Keks", 120, 20)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)

manager.display_all_products()
manager.total_inventory_value()