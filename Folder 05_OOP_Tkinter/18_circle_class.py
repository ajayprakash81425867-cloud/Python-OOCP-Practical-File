# Program 18: Create a class named Circle with area and circumference methods
# Author: Ajay

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
        
    def find_circumference(self):
        return 2 * math.pi * self.radius
        
    def find_area(self):
        return math.pi * (self.radius ** 2)

# Example usage
r = float(input("Enter the radius of the circle: "))
c = Circle(r)
print(f"Circumference of the circle: {c.find_circumference():.2f}")
print(f"Area of the circle: {c.find_area():.2f}")