# 06-2 · raise도 테스트해요 — pytest.raises
import pytest
from stats import average


def test_average():
    assert average([90, 80, 70]) == 80


def test_empty_list():
    with pytest.raises(ValueError):
        average([])
