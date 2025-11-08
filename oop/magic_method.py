class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return "Hello world"

point = Point(1, 2)
print(point)