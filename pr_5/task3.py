USD_TO_RUB = 90.0

def convert_usd_to_rub(amount_usd):
    """Перевести доллары в рубли по заданному курсу."""
    return amount_usd * USD_TO_RUB


dollars = float(input("Сумма в долларах: "))
rubles = convert_usd_to_rub(dollars)
print(f"{dollars:.2f} USD = {rubles:.2f} RUB")
