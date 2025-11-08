class Person:
    def __init__(self, name, secret):
        self.name = name

        # mangle __ <- private
        self.__secret = secret

    def reveal_secret(self):
        return f"My secret is {self.__secret}"


person = Person("John", "secret message")
print(person.name)

print(person.reveal_secret())