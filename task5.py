class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
# what a user sees when they print() the object
        return f"({self.x}, {self.y})"
    def __repr__(self):
# what shows up in the console or when the object is inspected
        return f"Point(x={self.x}, y={self.y})"
if __name__ == "__main__":
    p = Point(3, 4)
    print(p) # calls __str__ -> (3, 4)
    print(repr(p)) # calls __repr__ -> Point(x=3, y=4)
    points = [Point(1, 2), Point(5, 6)]
    print(points) # lists use __repr__ for each item by default