# 02-1 · 순서를 거꾸로 — 95점도 C?
score = int(input("점수를 넣어 주세요: "))

if score >= 70:
    grade = "C"
elif score >= 80:
    grade = "B"
elif score >= 90:
    grade = "A"
else:
    grade = "F"
print(f"{score}점 → {grade}")
