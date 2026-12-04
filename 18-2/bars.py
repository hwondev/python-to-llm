import numpy as np


def bars(values, lo, hi, k, width=40):           # 값을 k칸으로 나눠 막대로 찍어요
    counts, edges = np.histogram(values, bins=k, range=(lo, hi))
    for c, a, b in zip(counts, edges, edges[1:]):
        print(f"{(a + b) / 2:5.2f} {'█' * round(c / counts.max() * width)} {c:,}")
    return counts
