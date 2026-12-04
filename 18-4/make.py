import numpy as np

from models import answers

if __name__ == "__main__":                       # 시험 결과 파일 두 개 — 한 줄에 한 문제
    for name, p, n in (("a100", 0.80, 100), ("b100", 0.83, 100), ("a", 0.80, 5_000), ("b", 0.83, 5_000)):
        np.savetxt(f"{name}.txt", answers(p, n), fmt="%d")
        print(f"{name}.txt  {n:,}줄")
