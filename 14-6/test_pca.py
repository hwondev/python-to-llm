import numpy as np
from pca import pca
from words import WORDS, X


def test_centered():
    Z, D, share = pca(X)
    assert np.allclose(Z.mean(axis=0), 0)


def test_same_as_u_times_s():
    Z, D, share = pca(X)
    U, s, Vt = np.linalg.svd(X - X.mean(axis=0), full_matrices=False)
    assert np.allclose(Z, U[:, :2] * s[:2])


def test_neighbors():
    Z, D, share = pca(X)
    p = dict(zip(WORDS, Z))
    near = np.linalg.norm(p["고양이"] - p["강아지"])
    far = np.linalg.norm(p["고양이"] - p["버스"])
    assert near < far
