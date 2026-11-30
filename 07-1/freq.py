# 07-1 · 딕셔너리로 모든 글자를 한 번에 세기
from bigram import names

freq = {}
for name in names:
    for ch in name:
        freq[ch] = freq.get(ch, 0) + 1

print(f"글자 {len(freq)}개")
print(freq["서"], freq["준"])
top = sorted(freq.items(), key=lambda kv: kv[1], reverse=True)
print(top[:5])
