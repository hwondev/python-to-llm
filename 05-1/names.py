# 05-1 · 이름 목록에서 글자 모으기 — 리스트
names = ["서준", "하준", "도윤", "시우", "은우", "지호", "서윤", "하윤", "지아", "하은"]

chars = []
for name in names:
    for ch in name:
        if ch not in chars:
            chars.append(ch)

firsts = []
for name in names:
    firsts.append(name[0])

print(f"{len(names)}명 · {len(chars)}글자")
print(chars)
print("첫 글자", firsts)
print(f"'서'로 시작 {firsts.count('서')}명")
