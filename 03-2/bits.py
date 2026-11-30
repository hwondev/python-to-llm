# 03-2 · 실수 하나를 64비트로 열어 보기 — 부호 1 · 지수 11 · 가수 52
import struct
from decimal import Decimal

x = float(input("실수를 넣어 주세요: "))
n = struct.unpack(">Q", struct.pack(">d", x))[0]
b = f"{n:064b}"
print("부호", b[0])
print("지수", b[1:12], "→", int(b[1:12], 2) - 1023)
print("가수", b[12:])
print("정확한 값", Decimal(x))
