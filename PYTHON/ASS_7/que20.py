#Create a class Product with name and price.
#Create a class Order that contains multiple products.Add a method to calculate the total order amount.

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order(Product):
    def __init__(self):
        self.products = []

    def add_product(self, p):
        self.products.append(p)

    def total_amount(self):
        total = 0
        for p in self.products:
            total += p.price
        print("Total Order Amount =", total)

p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 500)
p3 = Product("Keyboard", 1000)
o = Order()

o.add_product(p1)
o.add_product(p2)
o.add_product(p3)

o.total_amount()