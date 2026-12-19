import math


def calculate_rectangle_area(width, height):
    """Вернуть площадь прямоугольника."""
    return width * height


def calculate_circle_area(radius):
    """Вернуть площадь круга."""
    return math.pi * radius ** 2


width = float(input("Ширина прямоугольника: "))
height = float(input("Высота прямоугольника: "))
radius = float(input("Радиус круга: "))
print(f"Площадь прямоугольника: {calculate_rectangle_area(width, height):.2f}")
print(f"Площадь круга: {calculate_circle_area(radius):.2f}")
