class Rectangle:
    def area(self):
        return self.l * self.b

    def perimeter(self):
        return 2 * (self.l + self.b)


class Square(Rectangle):
    def __init__(self, side):
        self.l = self.b = side


# objects
r = Rectangle()
r.l, r.b = 5, 3

s = Square(4)

print("Rectangle Area:", r.area())
print("Rectangle Perimeter:", r.perimeter())

print("Square Area:", s.area())
print("Square Perimeter:", s.perimeter())
