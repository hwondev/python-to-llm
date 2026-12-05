from docs import DOCS
from kmeans import assign, best
from text import counts, idf, tfidf, vocab

V = vocab(DOCS)
N = counts(DOCS, V)
w = idf(N)
C, lab = best(tfidf(N, w), 3)
new = ["아메리카노 원두 깔끔 좋음", "와이파이 콘센트 쿠폰 좋음"]
x = tfidf(counts(new, V), w)                     # 같은 낱말 목록 · 같은 무게로
for d, j in zip(new, assign(x, C)):
    print(f"{d} → 무리 {'abc'[j]}")
