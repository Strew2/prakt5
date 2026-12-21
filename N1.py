TAX_RATE = 0.13

def fmt(x): return f"{x:,.2f} руб.".replace(",", " ")

income = float(input("Доход: "))
tax = income * TAX_RATE
print(f"Доход: {fmt(income)}")
print(f"Налог: {fmt(tax)}")
print(f"На руки: {fmt(income - tax)}")