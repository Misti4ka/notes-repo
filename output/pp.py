import math
# Ввод длин сторон треугольника
side_a = float(input("Введите длину стороны а:"))
side_b = float(input("Введите длину стороны b:"))
side_c = float(input("Введите длину стороны c:"))

# Вычисляем полупериметр
perimetr_half = (side_a + side_b + side_c) / 2

# Вычисляем площадь по формуле Герона
area = math.sqrt(perimetr_half * (perimetr_half - side_a) *(perimetr_half - side_b) * (perimetr_half - side_c))

# Выводим результат
print(f"Площадь треугольника: {area:.2f}")