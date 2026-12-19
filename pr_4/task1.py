import math

print("!Формат значения x: x.y")
x = float(input("Введите одно значение x: "))

a = math.floor(x)
b = math.ceil(x)
c = a + b
print(c)
