# Практическая работа 3: исследование типов данных
# Задание 1
a = 42
b = 3.14159
c = "Hello, Python!"
d = True
e = [1, 2, 3]
f = (4, 5, 6)
g = {"name": "Alice", "age": 30}
h = {7, 8, 9}
i = None
print("a", type(a))
print("b", type(b))
print("c", type(c))
print("d", type(d))
print("e", type(e))
print("f", type(f))
print("g", type(g))
print("h", type(h))
print("i", type(i))
# Задание 2: изменяемость
my_list = [1, 2, 3]
print("Список до изменения:", my_list)
my_list[0] = 100
print("Список после изменения:", my_list)  # Элемент списка изменён на месте.
my_tuple = (1, 2, 3)
print("Кортеж:", my_tuple)
try:
  my_tuple[0] = 100
except TypeError as error:
  print("Кортеж неизменяемый:", error)
my_string = "cat"
print("Строка:", my_string)
try:
  my_string[0] = "b"
except TypeError as error:
  print("Строка неизменяемая:", error)
# Задание 3: преобразование строк ввода в целые числа
try:
  first = int(input("Первое целое число: "))
  second = int(input("Второе целое число: "))
  print("Сумма:", first + second)
except ValueError:
  print("Ошибка: введите целые числа, например 5 и 10.")
# Задание 4: выбор типов
# Количество студентов — int: целое число.
# Температура — float: может иметь дробную часть.
# Логин — str: текст.
# Уведомления включены — bool: да или нет.
# Любимые фильмы — list: упорядоченный изменяемый набор.
# Координаты точки — tuple: пара, которую не нужно менять.
# Уникальные ID товаров — set: хранит только уникальные значения.
# Страна и столица — dict: соответствие ключа и значения.
# Задание 5: коллекции
shopping_list = ["хлеб", "молоко", "яблоки", "хлеб"]
shopping_list.append("чай")
print("Покупки:", shopping_list)
unique_items = set(shopping_list)
print("Уникальные продукты:", unique_items)
# Множество удаляет повторы и не сохраняет порядок списка.
