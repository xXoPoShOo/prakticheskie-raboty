PRICE_PER_LITER = 49.5


def calculate_fuel_needed(distance_km, consumption):
    """Вычислить литры по расстоянию и расходу на 100 км."""
    return distance_km * consumption / 100


def calculate_fuel_cost(liters, price_per_liter):
    """Вычислить стоимость топлива."""
    return liters * price_per_liter


distance_km = float(input("Расстояние, км: "))
consumption = float(input("Расход, л/100 км: "))
liters = calculate_fuel_needed(distance_km, consumption)
cost = calculate_fuel_cost(liters, PRICE_PER_LITER)
print(f"Потребуется топлива: {liters:.2f} л")
print(f"Стоимость: {cost:.2f} руб.")
