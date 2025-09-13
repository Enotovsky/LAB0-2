import math

def calculate_circle_area(radius):
    return math.pi * radius ** 2

def is_positive(number):
    return number > 0

radius = 5
area = calculate_circle_area(radius)
print(area)

number = 5
print(is_positive(number))