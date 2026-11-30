# 02-2 · 7%씩 불면 몇 년 만에 두 배?
money = 100
years = 0
while money < 200:
    money = money * 1.07
    years += 1
print(f"{years}년 뒤 {money:.2f}")
