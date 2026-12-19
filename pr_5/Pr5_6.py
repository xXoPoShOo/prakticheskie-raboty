def calculate_distance(x1, y1, x2, y2):
    """
    Вычисляет евклидово расстояние между двумя точками.

    Args:
        x1, y1 (float): Координаты первой точки.
        x2, y2 (float): Координаты второй точки.

    Returns:
        float: Расстояние между точками.
    """
    distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return distance


def calculate_triangle_area(a, b, c):
    """
    Вычисляет площадь треугольника по трем сторонам (формула Герона).

    Args:
        a (float): Длина первой стороны.
        b (float): Длина второй стороны.
        c (float): Длина третьей стороны.

    Returns:
        float: Площадь треугольника.
    """
    p = (a + b + c) / 2
    area = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    return area


x1, y1 = map(float, input("Введите координаты точки A (x1 y1) через пробел: ").split())
x2, y2 = map(float, input("Введите координаты точки B (x2 y2) через пробел: ").split())
x3, y3 = map(float, input("Введите координаты точки C (x3 y3) через пробел: ").split())

side_ab = calculate_distance(x1, y1, x2, y2)
side_bc = calculate_distance(x2, y2, x3, y3)
side_ca = calculate_distance(x3, y3, x1, y1)

triangle_area = calculate_triangle_area(side_ab, side_bc, side_ca)

print("Площадь треугольника: ", triangle_area)
