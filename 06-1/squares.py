# 06-1 · 리스트 컴프리헨션 — 세 줄짜리 for를 한 줄로
squares = []
for x in range(1, 6):
    squares.append(x * x)
print(squares)

print([x * x for x in range(1, 6)])

names = ["서준", "하은", "서아", "도윤", "서진"]
print([n for n in names if n[0] == "서"])
