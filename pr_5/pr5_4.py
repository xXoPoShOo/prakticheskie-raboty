PI = 3.1416


def calculate_rectangle_area(width, height):
    """
    Вычисляет площадь прямоугольника.

    Args:
        width (float): Ширина прямоугольника.
        height (float): Высота прямоугольника.

    Returns:
        float: Площадь прямоугольника.
    """
    area = width * height
    return area


def calculate_circle_area(radius):
    """
    Вычисляет площадь круга.

    Args:
        radius (float): Радиус круга.

    Returns:
        float: Площадь круга.
    """
    area = PI * (radius ** 2)
    return area


rect_width = float(input("Введите ширину прямоугольника: "))
rect_height = float(input("Введите высоту прямоугольника: "))
rect_ploshad = calculate_rectangle_area(rect_width, rect_height)
print("Площадь прямоугольника: ", rect_ploshad)

circle_radius = float(input("Введите радиус круга: "))
circle_ploshad = calculate_circle_area(circle_radius)
print("Площадь круша:", circle_ploshad)