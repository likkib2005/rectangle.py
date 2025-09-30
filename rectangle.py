class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
        self.perimeter=2*(length+breadth)
    def get_area(self):
        return self.length*self.breadth
Rectangle_1=Rectangle(3,4)
print(f"area of rectangle is {Rectangle_1.get_area()}")
print(f"perimeter of rectangle is {Rectangle_1.perimeter}")

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def get_area(self):
        return self.length * self.breadth

    def get_perimeter(self):
        return 2 * (self.length + self.breadth)

Rectangle_1 = Rectangle(3, 4)
print(f"area of rectangle is {Rectangle_1.get_area()}")
print(f"perimeter of rectangle is {Rectangle_1.get_perimeter()}")
