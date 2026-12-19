dep = int(input("Введите число от 0 до 36: "))
if dep == 0:
    print("Зелёный")
elif 10 > dep > 1:
    if dep % 2 == 0:
        print("Чёрный")
    else:
        print("Красный")

elif 18 > dep > 11:
    if dep % 2 == 0:
        print("Красный")
    else:
        print("Чёрный")

elif 28 > dep > 19:
    if dep % 2 == 0:
        print("Чёрный")
    else:
        print("Красный")

elif 36 > dep > 29:
    if dep % 2 == 0:
        print("Красный")
    else:
        print("Чёрный")

else:
    print("Ошибка ввода")