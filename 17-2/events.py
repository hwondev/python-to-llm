from fractions import Fraction

import numpy as np

from dice import roll

S = range(1, 7)                                  # 표본공간: 나올 수 있는 눈 전부


def exact(event):                                # 세어서 구한 확률 = 맞는 눈 수 / 6
    return Fraction(sum(1 for s in S if event(s)), 6)


def even(s):                                     # 사건 A: 짝수
    return s % 2 == 0


def big(s):                                      # 사건 B: 5 이상
    return s >= 5


if __name__ == "__main__":
    r = roll(100_000)
    events = [("A 짝수", even), ("B 5 이상", big),
              ("A 그리고 B", lambda s: even(s) & big(s)),
              ("A 또는 B", lambda s: even(s) | big(s))]
    for name, ev in events:
        p = exact(ev)
        print(f"{str(p):>4} = {float(p):.4f}   던져서 {np.mean(ev(r)):.4f}   {name}")
