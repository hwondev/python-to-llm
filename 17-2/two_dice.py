from collections import Counter
from fractions import Fraction

import numpy as np

from dice import roll

counts = Counter(a + b for a in range(1, 7) for b in range(1, 7))   # 36가지를 모두 세기

if __name__ == "__main__":
    sums = roll(100_000) + roll(100_000)
    for s in range(2, 13):
        p = Fraction(counts[s], 36)
        sim = np.mean(sums == s)
        print(f"{s:>2}  {str(p):>5}  {float(p):.4f}  {sim:.4f}  {'#' * round(sim * 200)}")
