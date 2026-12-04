import math
from collections import Counter

from names import names

first = Counter(name[0] for name in names)       # 이름의 첫 글자를 세요
mle = {c: k / len(names) for c, k in first.items()}        # 센 비율 = 최대우도
even = {c: 1 / len(first) for c in first}                  # 모든 글자 똑같이


def loglike(q):                                  # 60개 이름의 첫 글자가 나올 로그 가능도
    return sum(k * math.log(q[c]) for c, k in first.items())


if __name__ == "__main__":
    for c, k in first.most_common(4):
        print(f"{c} {k:>2}번  센 비율 {mle[c]:.3f}  고르게 {even[c]:.3f}")
    print(f"첫 글자 {len(first)}종류 · 로그 가능도  센 비율 {loglike(mle):.1f}  고르게 {loglike(even):.1f}")
