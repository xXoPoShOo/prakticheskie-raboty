denga5000 = 5000
denga2000 = 2000
denga1000 = 1000
denga500 = 500
denga200 = 200
denga100 = 100


def calculate_denezhki(amount):
    """
    Рассчитывает количество купюр каждого номинала для выдачи суммы.

    Args:
        amount (int): Сумма для снятия (кратная 100).

    Returns:
        tuple: Количество купюр номиналом 5000, 2000, 1000, 500, 200 и 100.
    """
    count_5000 = amount // denga5000
    amount = amount % denga5000

    count_2000 = amount // denga2000
    amount = amount % denga2000

    count_1000 = amount // denga1000
    amount = amount % denga1000

    count_500 = amount // denga500
    amount = amount % denga500

    count_200 = amount // denga200
    amount = amount % denga200

    count_100 = amount // denga100

    return count_5000, count_2000, count_1000, count_500, count_200, count_100


money = int(input("Введите сумму для снятия (кратную 100): "))

c5000, c2000, c1000, c500, c200, c100 = calculate_denezhki(money)

print("Выдано купюр:")
print("5000 руб.: ",c5000, " шт.")
print(f"2000 руб.: ",c2000," шт.")
print(f"1000 руб.: ",c1000," шт.")
print(f"500 руб.: ",c500," шт.")
print(f"200 руб.: ",c200,' шт.')
print(f"100 руб.: ",c100,' шт.')