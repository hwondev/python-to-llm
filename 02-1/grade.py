# 02-1 · 점수 → 학점 — 처음 맞는 칸 하나만
score = int(input("점수를 넣어 주세요: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print(f"{score}점 → {grade}")
