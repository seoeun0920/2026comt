n = int(input("n 입력>> "))

# 보이는 3면(앞·위·왼쪽) 기준
visible = 3 * n * n - 3 * (n - 2) - 2
print("보이는 면 스티커 개수 :", visible)
