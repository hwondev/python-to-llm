from kmeans import best, cost, kmeans
from shop2 import X2

for k in range(1, 7):                            # ① X2 · best로 k 1 ~ 6
    c = cost(X2, *best(X2, k))
    print(f"① k = {k} · 비용 {c:6.1f} " + "#" * round(c / 50))
stuck = sum(cost(X2, *kmeans(X2, 4, seed=s)) > 100 for s in range(100))
print(f"② 시드 100개 중 갇힘 {stuck}번 · 비용 51.0 {100 - stuck}번")
