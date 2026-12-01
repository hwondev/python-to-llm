import numpy as np
from pm import pagerank

links = {0: [1, 2], 1: [2], 2: [0], 3: [0, 2]}  # 페이지 → 링크를 건 페이지들
for steps in (1, 2, 5, 50):
    print(f"{steps:>2}번 뒤   점수 {pagerank(links, steps=steps).round(4)}")
r = pagerank(links)
print("합", r.sum().round(4), "· 순위", np.argsort(-r))
