PI = 3.141592653589793

def calculate_rectangle_area(width, height):
    """Площадь прямоугольника."""
    return width * height

def calculate_circle_area(radius):
    """Площадь круга."""
    return PI * radius**2

w, h = map(float, input("Ширина и высота: ").split())
print(f"Прямоугольник: {calculate_rectangle_area(w, h):.2f}")
r = float(input("Радиус: "))
print(f"Круг: {calculate_circle_area(r):.2f}")