import numpy as np

from customers import X
from kmeans import assign, kmeans


def test_k2_merges_two_groups():                 # k 2 → 19명 · 11명
    C, lab = kmeans(X, 2)
    assert np.bincount(lab).tolist() == [19, 11]


def test_new_customers():                        # (8, 6) → a · (4, 12) → b
    C, lab = kmeans(X, 3)
    assert assign(np.array([[8, 6], [4, 12]]), C).tolist() == [0, 1]
