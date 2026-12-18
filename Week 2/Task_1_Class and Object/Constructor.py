class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_product(self):
        print("Product:", self.name)
        print("Price:", self.price)


p1 = Product("Laptop", 55000)

p1.display_product()