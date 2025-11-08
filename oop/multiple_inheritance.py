class Swim:
    def swim(self):
        print("I can swim")


class Fly:
    def fly(self):
        print("I can fly")


class Duck(Swim, Fly):
    pass


duck = Duck()
duck.fly()
duck.swim()