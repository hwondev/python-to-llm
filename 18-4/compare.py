import sys

import numpy as np

from ci import ci


def compare(a, b):                               # 같은 문제를 푼 두 방법 · 맞힘 1 · 틀림 0
    d = a - b                                    # 문제마다 차이 1 · 0 · −1
    lo, hi = ci(d)
    if lo > 0:
        verdict = "A가 나아요"
    elif hi < 0:
        verdict = "B가 나아요"
    else:
        verdict = "아직 몰라요"                  # 구간이 0을 품어요
    return float(np.mean(d)), lo, hi, verdict


if __name__ == "__main__":
    a, b = (np.loadtxt(f, dtype=int) for f in sys.argv[1:3])
    m, lo, hi, verdict = compare(a, b)
    print(f"{len(a):,}문제  A {a.mean():.1%}  B {b.mean():.1%}")
    print(f"차이 A − B = {m:+.3f}  구간 [{lo:+.3f}, {hi:+.3f}]  → {verdict}")
