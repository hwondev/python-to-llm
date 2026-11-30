# 02-1 · elif 없이 if만 — 마지막 값이 남아요
score = int(input("점수를 넣어 주세요: "))

if score >= 90:
    grade = "A"
if score >= 80:
    grade = "B"
if score >= 70:
    grade = "C"
print(f"{score}점 → {grade}")
