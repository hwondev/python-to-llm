import numpy as np

from question import best_cut


def best_question(X, y):                         # 특징마다 가장 좋은 자리 중 최고
    cands = [best_cut(X[:, j], y) + (j,) for j in range(X.shape[1])
             if len(np.unique(X[:, j])) > 1]     # 값이 하나뿐이면 못 잘라요
    return max(cands, key=lambda b: b[1]) if cands else None


class Tree:                                      # 질문을 거듭하는 나무
    def __init__(self, depth=3, min_leaf=1):
        self.depth, self.min_leaf = depth, min_leaf

    def fit(self, X, y):
        self.root = self.grow(X, y, self.depth)
        return self

    def grow(self, X, y, depth):                 # 마디 하나 — 자기를 다시 불러요
        leaf = {"p": float(y.mean()), "n": len(y)}
        if depth == 0 or y.min() == y.max():     # 깊이를 다 썼거나 깨끗하면 잎
            return leaf
        q = self.ask(X, y)
        if q is None or q[1] <= 0:               # 줄일 섞임이 없으면 잎
            return leaf
        c, _, j = q
        yes = X[:, j] >= c
        if min(yes.sum(), (~yes).sum()) < self.min_leaf:
            return leaf                          # 너무 작은 잎은 만들지 않아요
        return {**leaf, "j": j, "c": c,
                "yes": self.grow(X[yes], y[yes], depth - 1),
                "no": self.grow(X[~yes], y[~yes], depth - 1)}

    def ask(self, X, y):                         # 마디의 질문 — 자식이 바꿔 끼워요
        return best_question(X, y)

    def proba(self, X):                          # 날마다 뿌리에서 잎까지 내려가요
        out = []
        for x in X:
            node = self.root
            while "j" in node:
                node = node["yes"] if x[node["j"]] >= node["c"] else node["no"]
            out.append(node["p"])
        return np.array(out)

    def predict(self, X):
        return (self.proba(X) >= 0.5).astype(float)
