import numpy as np

from models import Scaler


class Powers:                                    # 기온 → z, z², …, z의 d제곱 + 주말 열
    def __init__(self, degree):
        self.degree = degree

    def fit(self, X):
        self.scaler = Scaler().fit(X[:, :1])     # 기온만 표준화해서 기억
        return self

    def transform(self, X):
        z = self.scaler.transform(X[:, :1])[:, 0]
        cols = [z ** k for k in range(1, self.degree + 1)]
        return np.column_stack(cols + [X[:, 1]])
