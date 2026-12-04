import numpy as np

from forest import Forest, RandomTree, bootstrap


def test_bootstrap_repeats():                    # 같은 날을 또 뽑을 수 있어요
    i = bootstrap(np.random.default_rng(0), 60)
    assert len(i) == 60 and len(np.unique(i)) < 60
    assert i.min() >= 0 and i.max() < 60


def test_forest_is_mean():                       # 숲의 확률 = 나무 확률의 평균
    X = np.array([[20.0, 0], [20, 1], [30, 0], [30, 1]])
    y = np.array([0.0, 0, 0, 1])
    f = Forest(n=7).fit(X, y)
    mean = np.mean([t.proba(X) for t in f.trees], axis=0)
    assert len(f.trees) == 7 and np.allclose(f.proba(X), mean)


def test_random_tree_falls_back():               # 뽑은 특징이 한 값뿐이면 모두 봐요
    X = np.array([[20.0, 1], [30, 1]])          # 주말 열은 한 값뿐
    for s in range(5):
        t = RandomTree(np.random.default_rng(s)).fit(X, np.array([0.0, 1]))
        assert t.root["j"] == 0
