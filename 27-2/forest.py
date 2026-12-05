import numpy as np

from question import best_cut
from tree import Tree, best_question


def bootstrap(rng, n):                           # n번 뽑되 뽑은 날을 또 뽑을 수 있게
    return rng.integers(0, n, n)


class RandomTree(Tree):                          # 마디마다 특징 하나를 제비뽑아 묻는 나무
    def __init__(self, rng, depth=99):
        super().__init__(depth)
        self.rng = rng

    def ask(self, X, y):
        j = int(self.rng.integers(X.shape[1]))   # 이번 마디에서 볼 특징
        if len(np.unique(X[:, j])) == 1:         # 그 특징으로 못 자르면 모두 보기
            return best_question(X, y)
        return best_cut(X[:, j], y) + (j,)


class Forest:                                    # 조금씩 다른 나무 여럿의 평균
    def __init__(self, n=50, draw=True, seed=0):
        self.n, self.draw, self.seed = n, draw, seed

    def fit(self, X, y):
        rng = np.random.default_rng(self.seed)
        self.trees = []
        for _ in range(self.n):
            i = bootstrap(rng, len(y))           # 나무마다 다르게 뽑은 예순 날
            t = RandomTree(rng) if self.draw else Tree(depth=99)
            self.trees.append(t.fit(X[i], y[i]))
        return self

    def proba(self, X):                          # 나무마다 확률을 내고 평균
        return np.mean([t.proba(X) for t in self.trees], axis=0)

    def predict(self, X):
        return (self.proba(X) >= 0.5).astype(float)
