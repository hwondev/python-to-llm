import numpy as np
import pytest
from faces import by_cells, by_columns, by_rows, by_outers


@pytest.mark.parametrize("way", [by_cells, by_columns, by_rows, by_outers])
def test_four_faces_same_answer(way):
    rng = np.random.default_rng(1)
    A = rng.integers(-9, 10, size=(3, 4))        # 정사각형이 아니어도 돼요
    B = rng.integers(-9, 10, size=(4, 2))
    assert np.array_equal(way(A, B), A @ B)
