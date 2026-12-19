def calculate_bmi(weight, height):
    """
    Вычисляет Индекс Массы Тела (ИМТ).

    Args:
        weight (float): Вес человека в килограммах.
        height (float): Рост человека в метрах.

    Returns:
        float: Рассчитанный индекс массы тела.
    """
    bmi = weight / (height * height)
    return bmi


weight, height = map(float, input("Введите вес (в кг) и рост (в метрах(например 1.60)) через пробел: ").split())

result = calculate_bmi(weight, height)

print("Ваш индекс массы тела (ИМТ): ", result)
