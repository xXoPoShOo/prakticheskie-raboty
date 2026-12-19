number = int(input("Номер от 0 до 36: "))

if not 0 <= number <= 36:
    print("ошибка ввода")
elif number == 0:
    print("зеленый")
elif 1 <= number <= 10 or 19 <= number <= 28:
    if number % 2 == 1:
        print("красный")
    else:
        print("черный")
else:
    if number % 2 == 0:
        print("красный")
    else:
        print("черный")
