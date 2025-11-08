# Real Duck
class Duck:
    def quack(self):
        print('quack')

class Person:
    def quack(self):
        print('quack')


# Duck Typing
def say_quack(obj):
    obj.quack()


duck = Duck()
person = Person()

say_quack(person)