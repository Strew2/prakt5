USD_TO_RUB = 95.50

def convert_usd_to_rub(amount_usd):
    """Переводит доллары в рубли."""
    return amount_usd * USD_TO_RUB

usd = float(input("Доллары: "))
print(f"{usd:.2f} USD = {convert_usd_to_rub(usd):.2f} руб.")