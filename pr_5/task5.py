DENOMINATIONS = (5000, 2000, 1000, 500, 200, 100)

amount = int(input("Сумма, кратная 100: "))
if amount <= 0 or amount % 100 != 0:
    print("Сумма должна быть положительной и кратной 100.")
else:
    for denomination in DENOMINATIONS:
        count = amount // denomination
        amount = amount % denomination
        print(f"{denomination} руб.: {count} шт.")
