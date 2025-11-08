class Point:
    def __init__(self, x,y,z):
        # property
        # 'self' refer to initialize current object -> point object
        self.x = x
        self.y = y
        self.z = z



point = Point(10)  # Object Init

print("point x", point.x)

point2 = Point(20)
print("point x2", point2.x)
