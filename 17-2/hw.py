from fractions import Fraction

import numpy as np

from dice import roll

pairs = [(a, b) for a in range(1, 7) for b in range(1, 7)]   # (왼쪽 a, 오른쪽 b) 36쌍


def exact(event):                                # 맞는 쌍 수 / 36
    return Fraction(sum(1 for a, b in pairs if event(a, b)), 36)


def show(name, p, hits):                         # 세어서 구한 값 · 던져서 잰 비율
    print(f"{name} {str(p):>5} = {float(p):.4f}   던져서 {np.mean(hits):.4f}")


if __name__ == "__main__":
    a, b = roll(100_000), roll(100_000)
    same = exact(lambda a, b: a == b)
    ten = exact(lambda a, b: a + b >= 10)
    six = 1 - exact(lambda a, b: a != 6 and b != 6)          # 반대 사건: 6이 하나도 없음
    show("두 눈이 같음  ", same, a == b)
    show("합이 10 이상  ", ten, a + b >= 10)
    show("6이 하나 이상 ", six, (a == 6) | (b == 6))
