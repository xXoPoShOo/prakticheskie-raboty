temperature = float(input("Температура: "))
presssure = float(input("Верхнее давление: "))
pulse = float(input("Пульс: "))

if (36 <= temperature <= 37 and 110 <= pressure <= 130
        and 60 <= pulse <= 100):
    print("Норма")
elif (35 <= temperature <= 38 and 105 <= pressure <= 140
        and 55 <= pulse <= 110):
    print("Лёгкое отклонение")
else:
    print("Обратитесь к врачу")
