import math

x1 = float(input("Задайте координату x первой точки: "))
y1 = float(input("Задайте координату y первой точки: "))

x2 = float(input("Задайте координату x второй точки: "))
y2 = float(input("Задайте координату y второй точки: "))

p = math.sqrt((x1-x2)**2 + (y1-y2)**2)

print(p)