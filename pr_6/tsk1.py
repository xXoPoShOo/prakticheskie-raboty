temp = float(input("Введите температуру: "))
davl = int(input("Введите давление(верхнее): "))
puls = int(input("Введите пульс(уд\мин): "))

if (temp < 35.0 or temp > 38.0) or (davl < 105 or davl > 140) or (puls < 55 or puls > 110):
    print("Состояние: НУЖЕН ВРАЧ")

elif (35 <= temp < 36 or 37 < temp <= 38) or (105 <= davl < 110 or 130 < davl <= 140) or (100 < puls <= 110 or 55 <= puls < 60):
    print("Состояние: лёгкое недомогание")

else:
    print("Состояние: Нормальное")
