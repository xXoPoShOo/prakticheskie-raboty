nalog = 0.13


def calculate_tax(income):
    """Считает сумму налога и доход после его вычета."""
    tax = income * nalog
    net_income = income - tax
    return tax, net_income


total_income = float(input("Введите ваш годовой доход: "))

tax_amount, after_tax = calculate_tax(total_income)

print("Общая сумма дохода: ", total_income)
print("Сумма рассчитанного налога: ", tax_amount)
print("Сумма «на руки» после вычета налога: ", after_tax)