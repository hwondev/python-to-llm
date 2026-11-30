# 06-3 · 잡은 버그는 테스트로 남겨요 — 다시 생기면 바로 알 수 있게
from biggest import biggest
from count_b import count_batchim


def test_biggest_negative():
    assert biggest([-3, -8, -5]) == -3


def test_count_skips_space():
    assert count_batchim("강 아지!") == 1
