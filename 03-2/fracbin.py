# 03-2 · 0과 1 사이 소수를 2진수로 — 2를 곱해 1을 넘으면 1, 아니면 0
text = input("0과 1 사이의 소수: ")
num = int(text[2:])          # "0.1" → 1
den = 10 ** len(text[2:])    # → 10  (1/10을 정수 둘로 정확히)
bits = ""
for i in range(40):
    if num == 0:
        break
    num = num * 2
    if num >= den:
        bits = bits + "1"
        num = num - den
    else:
        bits = bits + "0"
if num == 0:
    print("0." + bits, "(끝)")
else:
    print("0." + bits, "… (계속돼요)")
