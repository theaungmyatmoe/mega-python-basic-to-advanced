class Product:
    def __init__(self, price):
        self.price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError('Price must be greater than 0')
        self.__price = value


try:
    product = Product(100)
    product.price = -100
    print(product.price)
except ValueError as e:
    print(e)
