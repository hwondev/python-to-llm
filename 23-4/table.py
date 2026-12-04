import csv

import numpy as np


def to_array(values):                            # 글자 목록 → 배열 하나
    try:
        return np.array([float(v) if v else np.nan for v in values])
    except ValueError:                           # 숫자가 아니면 글자 배열로
        return np.array(values)


def cell(x):                                     # 칸 하나를 글자로
    return f"{x:g}" if isinstance(x, float) else str(x)


class Table:                                     # 표 = 열 이름 → 배열 하나
    def __init__(self, cols):
        self.cols = cols

    def __len__(self):
        return len(next(iter(self.cols.values())))

    def __getitem__(self, key):
        if isinstance(key, str):                 # t["cups"] → 열 하나
            return self.cols[key]
        return Table({k: v[key] for k, v in self.cols.items()})  # 줄 고르기

    def show(self, n=5):                         # 앞 n줄을 표처럼
        print(" ".join(f"{k:>9}" for k in self.cols))
        for i in range(min(n, len(self))):
            cells = [cell(v[i]) for v in self.cols.values()]
            print(" ".join(f"{c:>9}" for c in cells))


def read_csv(path):                              # CSV 파일 → Table
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))           # 줄마다 딕셔너리 하나
    return Table({k: to_array([r[k] for r in rows]) for k in rows[0]})


def group(t, key, col, fn=np.mean):              # key 값마다 col을 fn으로 요약
    return {k: fn(t[t[key] == k][col]) for k in np.unique(t[key])}


def join(left, right, on):                       # on 값이 같은 줄끼리 붙이기
    where = {k: i for i, k in enumerate(right[on])}  # 값 → 오른쪽 줄 번호
    idx = np.array([where[k] for k in left[on]])
    cols = dict(left.cols)
    for name, col in right.cols.items():
        if name != on:
            cols[name] = col[idx]                # 왼쪽 줄 순서로 맞춰 붙여요
    return Table(cols)
