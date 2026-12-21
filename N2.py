weight, height = map(float, input("Вес и рост: ").split())
print(f"ИМТ: {weight / height**2:.1f}")