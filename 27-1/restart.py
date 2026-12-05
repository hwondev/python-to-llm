from kmeans import best, cost
from look import show
from shop2 import X2

C, lab = best(X2, 4)                             # seed 0~9 중 비용이 가장 작은 답
show(X2, lab, C)
print(f"열 번 중 가장 좋은 답 · 비용 {cost(X2, C, lab):.1f}")
