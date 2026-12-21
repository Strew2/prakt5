FUEL_PRICE = 49.5

def fuel_needed(distance_km, liters_per_100km):
    """Расход топлива на поездку."""
    return distance_km * liters_per_100km / 100

def trip_cost(fuel_liters, price=FUEL_PRICE):
    """Стоимость поездки."""
    return fuel_liters * price

d = float(input("Расстояние (км): "))
l = float(input("Расход (л/100 км): "))
f = fuel_needed(d, l)
print(f"Топливо: {f:.2f} л")
print(f"Стоимость: {trip_cost(f):.2f} руб.")