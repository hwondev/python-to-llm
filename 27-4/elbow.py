from customers import X
from kmeans import cost, kmeans

for k in range(1, 7):                            # k를 1부터 6까지
    C, lab = kmeans(X, k)
    c = cost(X, C, lab)
    print(f"k = {k} · 비용 {c:6.1f} " + "#" * round(c / 25))
