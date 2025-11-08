class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def origin(cls, x, y):  # Point()
        return cls(x, y) # instantize

    def greet(self):
        return "Hello World!"

point = Point(x=1, y=2)
print(point.x)
print(point.y)
print(point.greet())

# class method
point_origin = point.origin(10, 20)
print(point_origin.x)
print(point_origin.y)
print(point_origin.greet())