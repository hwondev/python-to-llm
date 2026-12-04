from compare import compare
from models import answers

if __name__ == "__main__":
    for n in (100, 1_000, 10_000, 100_000):
        m, lo, hi, verdict = compare(answers(0.80, n), answers(0.83, n))
        print(f"{n:>7,}문제  차이 {m:+.3f}  구간 [{lo:+.3f}, {hi:+.3f}]  폭 {hi - lo:.3f}  → {verdict}")
