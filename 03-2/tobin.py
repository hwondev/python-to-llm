# 03-2 · 10진수를 2진수로 — 2로 나눈 나머지를 거꾸로 모으기
x = int(input("0 이상의 정수: "))
n = x
bits = ""
while n > 0:
    bits = str(n % 2) + bits
    n = n // 2
if bits == "":
    bits = "0"
print(f"{x} → {bits}")
print(f"bin({x}) → {bin(x)}")
