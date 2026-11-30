# 07-1 · 튜플을 키로 — 바이그램 횟수 표를 딕셔너리로
from bigram import names

pairs = {}
for name in names:
    word = "." + name + "."
    for a, b in zip(word, word[1:]):
        pairs[(a, b)] = pairs.get((a, b), 0) + 1

print(f"짝 {len(pairs)}종류 · 표 칸은 {34 * 34}개")
print(pairs[(".", "서")], pairs[("서", ".")], pairs[("서", "준")])
print(("준", "서") in pairs)
