from docs import DOCS
from text import counts, idf, vocab

V = vocab(DOCS)
N = counts(DOCS, V)
w = idf(N)
for word in ("좋음", "원두", "달콤", "아메리카노"):
    j = V.index(word)
    print(f"{word}: 글 {int((N[:, j] > 0).sum())}개에 나옴 · 무게 {w[j]:.2f}")
