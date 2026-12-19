ferzdo = int(input("введите координату первой клетки(от 1 до 8): "))
ferzdo1 = int(input("введите координату второй клетки(от 1 до 8): "))

ferzposle = int(input("введите координату первой клетки(от 1 до 8): "))
ferzposle2 = int(input("введите координату второй клетки(от 1 до 8): "))

k = (ferzdo + ferzdo1 + ferzposle + ferzposle2)
if 32 >= k >= 4:
    if (ferzdo == ferzposle) or (ferzdo1 == ferzposle2) or (abs(ferzdo - ferzposle) == abs(ferzdo1 - ferzposle2)):
        print("YES")
    else:
        print("NO")
else:
    print("Ошибка ввода")