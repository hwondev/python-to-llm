import math
from collections import Counter

import numpy as np

from names import names

ps = np.linspace(0, 1, 101)
L = ps ** 5 * (1 - ps) ** 15                     # 앞면 5 · 뒷면 15
best = round(float(ps[np.argmax(L)]), 2)

last = Counter(name[1] for name in names)        # 이름의 끝 글자
mle = {c: k / len(names) for c, k in last.items()}
even = {c: 1 / len(last) for c in last}


def loglike(q):
    return sum(k * math.log(q[c]) for c, k in last.items())


if __name__ == "__main__":
    print(f"① 앞면 5 / 20  가장 그럴듯한 p = {best}  k / n = {5 / 20}")
    print(f"② 끝 글자 {len(last)}종류 · 로그 가능도  센 비율 {loglike(mle):.1f}  고르게 {loglike(even):.1f}")
