mesto = int(input("Введите номер места: "))

if mesto >= 1 and mesto < 5:
    print("Ваше купе под номером 1")

elif mesto > 4 and mesto < 9:
    print("Ваше купе под номером 2")

elif mesto > 8 and mesto < 13:
    print("Ваше купе под номером 3")

elif mesto > 12 and mesto <17:
    print("Ваше купе под номером 4")

elif mesto > 16 and mesto < 21:
    print("Ваше купе под номером 5")

elif mesto > 20 and mesto < 25:
    print("Ваше купе под номером 6")

elif mesto > 24 and mesto < 30:
    print("Ваше купе под номером 7")

elif mesto > 28 and mesto < 33:
    print("Ваше купе под номером 8")

elif mesto > 32 and mesto < 37:
    print("Ваше купе под номером 9")

else:
    print("Ошибка! В вагоне нет места с таким номером")