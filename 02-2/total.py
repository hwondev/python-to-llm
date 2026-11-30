# 02-2 · 합계 계산기 — 빈 줄이면 끝
total = 0
while True:
    text = input("숫자 (끝내려면 그냥 Enter): ")
    if not text:
        break
    if not text.isdigit():
        print("  숫자만 넣어 주세요")
        continue
    total += int(text)
print(f"합계: {total}")
