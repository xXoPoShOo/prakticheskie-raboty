number = int(input("Номер от 0 до 36: "))

if not 0 <= number <= 36:
    print("ошибка ввода")
elif number == 0:
    print("зеленый")
elif ((1 <= number <= 10 or 19 <= number <= 28) and number % 2 == 1
      or (11 <= number <= 18 or 29 <= number <= 36) and number % 2 == 0):
    print("красный")
else:
    print("черный")
