USD_TO_RUB = 97.30


def convert_usd_to_rub(amount_usd):
    """
    Конвертирует сумму из долларов в рубли.

    Args:
        amount_usd (float): Сумма в долларах.

    Returns:
        float: Рассчитанная сумма в рублях.
    """
    amount_rub = amount_usd * USD_TO_RUB
    return amount_rub


dollars = float(input("Введите сумму в долларах: "))

rubles = convert_usd_to_rub(dollars)

print("Сумма в рублях: ", rubles ," руб.")