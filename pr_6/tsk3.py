verx = int(input("Введите координату столбца: "))
bok = int(input("Введите координату  строки: "))

verx2 = int(input("Введите координату 2 столбца: "))
bok2 = int(input("Введите координату 2 строки: "))

if verx == bok2:
    print("YES")

elif (verx + bok) % 2 == (verx2 + bok2) % 2:
    print("YES")

else:
    print("NO")