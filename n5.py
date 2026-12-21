BANKNOTES = (5000, 2000, 1000, 500, 200, 100)

def calculate_banknotes(amount):
    """Купюры для выдачи суммы (жадный алгоритм)."""
    result = {}
    for note in BANKNOTES:
        count = amount // note
        if count:
            result[note] = count
        amount %= note
    return result

amount = int(input("Сумма: "))
for note, count in calculate_banknotes(amount).items():
    print(f"{note} × {count}")