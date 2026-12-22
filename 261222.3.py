a = float(input("첫 번째 값: "))
b = float(input("두 번째 값: "))
c = float(input("세 번째 값: "))

square_area = a ** 2
rectangle_area = a * b
triangle_area = 0.5 * b * c
parallelogram_area = b * c
trapezoid_area = c * (a + b) / 2
box_area = 2 * (a * b + a * c + b * c)
cube_area = 6 * (a ** 2)
ring_area = 3.14 * (a ** 2 - b ** 2)

print("Square의 한 변의 길이는 " + str(a) + " 이고 넓이는 " + str(square_area))
print("Rectangle의 가로 " + str(a) + ", 세로 " + str(b) + "이고, 넓이는 " + str(rectangle_area))
print("Triangle: " + str(triangle_area))
print("Parallelogram: " + str(parallelogram_area))
print("Trapezoid: " + str(trapezoid_area))
print("Rectangular Box: " + str(box_area))
print("Cube: " + str(cube_area))
print("Circular Ring: " + str(ring_area))

