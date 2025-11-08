class Animal:
    def eat(self):
        print('eat')

class Dog(Animal):

    # override -> functionality change , method overriding
    def eat(self):
        print('eat something serious')


dog = Dog()
dog.eat()
