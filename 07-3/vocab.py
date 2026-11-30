# 07-3 · 낱말 → 번호 사전 — LLM이 글을 숫자로 바꾸는 첫걸음
from sentences import lines

vocab = {".": 0}
for line in lines:
    for word in line.split():
        if word not in vocab:
            vocab[word] = len(vocab)

print(f"낱말 {len(vocab)}개 (점 포함)")
print(vocab["나는"], vocab["파이썬을"], vocab["고양이는"])
ids = [vocab[w] for w in "고양이는 오늘 파이썬을 배운다".split()]
print(ids)
