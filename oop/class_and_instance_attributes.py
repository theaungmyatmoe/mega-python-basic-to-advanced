# Property = Attribute, Field, State

class Circle:
    radius = 3.142  # shared

    # shared class Attribute

    def __init__(self, x):
        self.x = x  # Instance Attribute


circle1 = Circle(x=1)  # object instance 1
print("circle 1: ", circle1.x)
print("circle 1 radius: ", circle1.radius)

circle2 = Circle(x=2)  # object instance 2
print("circle 2: ", circle2.x)
print("circle 2 radius: ", circle2.radius)

print("circle 1", circle1)
print("circle 2", circle2)
