# 02-1 · 빈 입력 거르기 — 빈 글자는 거짓
name = input("이름을 넣어 주세요: ")

if not name:
    print("이름이 비었어요.")
else:
    print(f"반가워요, {name}님!")
