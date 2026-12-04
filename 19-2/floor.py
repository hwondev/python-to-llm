import math
from collections import Counter

from entropy import entropy
from names import names

heads, n = 7, 10
best = -(heads * math.log(0.7) + (n - heads) * math.log(0.3)) / n     # 19-1 손실의 바닥

first = Counter(name[0] for name in names)
ratios = [k / len(names) for k in first.values()]
ll = sum(k * math.log(k / len(names)) for k in first.values())        # 19-1 first.py의 센 비율 로그 가능도

if __name__ == "__main__":
    print(f"동전  19-1 손실의 바닥 {best:.4f}  엔트로피(0.7) {entropy([0.7, 0.3]):.4f}")
    print(f"첫 글자  −로그 가능도 ÷ 60 = {-ll / len(names):.4f}  엔트로피 {entropy(ratios):.4f}")
    print(f"첫 글자 {len(first)}종류를 고르게  log 24 = {math.log(len(first)):.4f}")
