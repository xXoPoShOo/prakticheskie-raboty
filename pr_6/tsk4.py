slondo = int(input("введите координату первой клетки(от 1 до 8): "))
slondo1 = int(input("введите координату второй клетки(от 1 до 8): "))

slonposle = int(input("введите координату первой клетки(от 1 до 8): "))
slonposle1= int(input("введите координату второй клетки(от 1 до 8): "))

k =(slondo + slondo1 + slonposle + slonposle1)
if 32 >= k >= 4:
    if abs(slondo1 - slonposle) == abs(slondo1 - slonposle1):
        print("YES")
    else:
        print("NO")
else:
    print("цифры не могут быть меньше 0 или больше 8!")