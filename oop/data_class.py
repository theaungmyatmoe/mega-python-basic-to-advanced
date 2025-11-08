import dataclasses


# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

@dataclasses.dataclass(frozen=True)
class Point:
    x: float
    y: float


point = Point(1, 2)
point2 = Point(1, 2)

print(point)
print(point2)
print(point == point2)
