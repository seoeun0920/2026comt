x = float(input("2진수 입력>> "))

scaled = int(x * 100)   # 예: 110.11 -> 11011

d2 = scaled // 10000
d1 = (scaled % 10000) // 1000
d0 = (scaled % 1000) // 100
f1 = (scaled % 100) // 10
f0 = scaled % 10

result = d2 * 4 + d1 * 2 + d0 * 1 + f1 * 0.5 + f0 * 0.25
print("변환된 10진수 :", result)

