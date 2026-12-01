import numpy as np
from picture import draw


def pieces(A, k):
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    return U[:, :k] @ np.diag(s[:k]) @ Vt[:k]


def test_all_pieces():
    img = draw()
    assert np.allclose(pieces(img, 240), img)


def test_more_is_better():
    img = draw()
    errs = [np.linalg.norm(img - pieces(img, k)) for k in (1, 5, 10, 20)]
    assert all(a > b for a, b in zip(errs, errs[1:]))


def test_box_is_one_piece():
    box = np.zeros((40, 50))
    box[10:30, 5:20] = 1.0                       # 반듯한 네모 하나
    assert np.linalg.matrix_rank(box) == 1
