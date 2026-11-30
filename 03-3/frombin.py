# 03-3 · 03-2 과제 답 — 2진수 문자열을 10진수로 (int(…, 2) 없이)
text = input("2진수: ")
value = 0
for ch in text:
    value = value * 2 + int(ch)
print(f"{text} → {value}")
print("int로 확인 →", int(text, 2))
