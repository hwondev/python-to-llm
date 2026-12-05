from docs import DOCS
from text import counts, vocab

V = vocab(DOCS)
N = counts(DOCS, V)
print(f"글 {len(DOCS)}개 · 낱말 {len(V)}개 · 표 {N.shape}")
for i in (0, 3):                                 # 짧은 커피 후기 · 긴 커피 후기
    print(f"{i}번:", {w: int(c) for w, c in zip(V, N[i]) if c})
