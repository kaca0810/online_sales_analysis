from product01 import Product
from product_manager import ProductManager
from cart import Cart

manager = ProductManager()

p1 = Product("Sok od jabuke", 180, 10)
p2 = Product("Kafa", 400, 5)
p3 = Product("Keks", 120, 20)

manager.add_product(p1)
manager.add_product(p2)
manager.add_product(p3)


moja_korpa = Cart()

moja_korpa.add_to_cart(p1)
moja_korpa.add_to_cart(p2)
moja_korpa.add_to_cart(p3)

moja_korpa.display_cart()