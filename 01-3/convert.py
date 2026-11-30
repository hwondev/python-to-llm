# 01-3 · 단위 변환기 — 숫자 하나를 넣으면 네 가지 단위로 바꿔 보여 줘요
x = float(input("숫자를 넣어 주세요: "))

print(f"{x} °C = {x * 9 / 5 + 32:.1f} °F")
print(f"{x} km = {x / 1.609344:.2f} mi")
print(f"{x} kg = {x / 0.45359237:.2f} lb")
print(f"{x} cm = {x / 2.54:.2f} in")
