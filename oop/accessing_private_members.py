class Person:
    def __init__(self, name, secret):
        self.name = name
        self.__secret = secret

    # private attribute getter
    def get_secret(self):
        return self.__secret

    # private attribute setter
    def set_secret(self, secret):
        self.__secret = secret

person = Person("", "secret message")

print(person.get_secret()) # getter

person.set_secret("new secret message") # setter
print(person.get_secret()) # getter

# mangling
print(person._Person__secret)