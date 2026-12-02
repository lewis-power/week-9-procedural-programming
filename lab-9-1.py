# Lab 9 - Exercise 1

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def display_info(self):
        print(f"Width: {self.width}cm")
        print(f"Height: {self.height}cm")
        print(f"Area: {self.area()}cm2")
        print(f"Perimeter: {self.perimeter()}cm")

# Example to test the Rectangle class
rect = Rectangle(5, 3)
rect.display_info()
