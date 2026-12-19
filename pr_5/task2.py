weight, height = map(float, input("Вес (кг) и рост (м) через пробел: ").split())
bmi = weight / (height ** 2)
print(f"ИМТ: {bmi:.1f}")
