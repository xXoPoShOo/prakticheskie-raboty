import math


def calculate_distance(x1, y1, x2, y2):
    """Найти расстояние между двумя точками."""
    return math.hypot(x2 - x1, y2 - y1)


def calculate_triangle_area(a, b, c):
    """Найти площадь по трём сторонам по формуле Герона."""
    semi_perimeter = (a + b + c) / 2
    product = semi_perimeter * (semi_perimeter - a) * (semi_perimeter - b) * (semi_perimeter - c)
    return math.sqrt(max(0, product))


x1, y1 = map(float, input("Координаты первой вершины: ").split())
x2, y2 = map(float, input("Координаты второй вершины: ").split())
x3, y3 = map(float, input("Координаты третьей вершины: ").split())
side_a = calculate_distance(x1, y1, x2, y2)
side_b = calculate_distance(x2, y2, x3, y3)
side_c = calculate_distance(x3, y3, x1, y1)
area = calculate_triangle_area(side_a, side_b, side_c)
print(f"Площадь треугольника: {area:.2f}")
