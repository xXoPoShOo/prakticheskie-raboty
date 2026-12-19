TAX_RATE = 0.13

income = float(input("Годовой доход: "))
tax = income * TAX_RATE
net_income = income - tax
print(f"Доход: {income:,.2f}")
print(f"Налог: {tax:,.2f}")
print(f"После налога: {net_income:,.2f}")
