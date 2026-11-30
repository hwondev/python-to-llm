# 02-1 · 01-3 과제 답 — 미터 → 피트 한 줄
x = float(input("숫자를 넣어 주세요: "))

print(f"{x} °C = {x * 9 / 5 + 32:.1f} °F")
print(f"{x} km = {x / 1.609344:.2f} mi")
print(f"{x} kg = {x / 0.45359237:.2f} lb")
print(f"{x} cm = {x / 2.54:.2f} in")
print(f"{x} m = {x / 0.3048:.2f} ft")
