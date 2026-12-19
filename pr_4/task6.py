import math
x = float(input("Задайте число градусов: "))
a = math.radians(x)

sincostg = math.sin(x) + math.cos(x) + (math.tan(x) ** 2)

print("итог: ", sincostg)