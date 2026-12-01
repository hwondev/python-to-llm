import numpy as np
from pm import link_matrix, pagerank, steps_needed, with_eigs


def test_with_eigs():
    assert np.allclose(np.linalg.eigvalsh(with_eigs(3, 2)), [2, 3])


def test_slower_when_ratio_near_one():
    assert steps_needed(with_eigs(3, 1)) < steps_needed(with_eigs(3, 2.7))


def test_pagerank_is_eigenvector():
    links = {0: [1, 2], 1: [2], 2: [0], 3: [0, 2]}
    G = 0.85 * link_matrix(links) + 0.15 / 4
    r = pagerank(links)
    assert np.isclose(r.sum(), 1)
    assert np.allclose(G @ r, r)                 # 고유값 1의 고유벡터
