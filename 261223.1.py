n = int(input("3자리 2진수 입력>> "))

d2 = n // 100
d1 = (n % 100) // 10
d0 = n % 10

result = d2 * 4 + d1 * 2 + d0 * 1
print("변환된 10진수 :", result)
