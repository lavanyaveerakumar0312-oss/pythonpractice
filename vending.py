class Machine:
    def machine_name(self):
        print("Welcome to Smart Vending Machine")
class Product(Machine):
    def product_name(self):
        print("Product: Dairy Milk")
p = Product()
p.machine_name()
p.product_name()
class Machine:
    def machine_name(self):
        print("Smart Vending Machine")
class Product(Machine):
    def product_name(self):
        print("Product: Biscuit")
class Snack(Product):
    def snack_type(self):
        print("Type: Snack")
s = Snack()
s.machine_name()
s.product_name()
s.snack_type()
class Machine:
    def machine_status(self):
        print("Machine is ready")
class Payment:
    def payment_method(self):
        print("Payment accepted")
class SmartVendingMachine(Machine, Payment):
    def purchase(self):
        print("Product purchased successfully")
v = SmartVendingMachine()
v.machine_status()
v.payment_method()
v.purchase()
class Product:
    def product_details(self):
        print("Available in Vending Machine")
class Snack(Product):
    def snack_name(self):
        print("Lays")
class Drink(Product):
    def drink_name(self):
        print("Sprite")
class Chocolate(Product):
    def chocolate_name(self):
        print("Dairy Milk")
s = Snack()
d = Drink()
c = Chocolate()

s.product_details()
s.snack_name()

d.product_details()
d.drink_name()

c.product_details()
c.chocolate_name()