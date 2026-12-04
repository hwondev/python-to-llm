import math

from hw import h_first, h_last


def test_alphabet():                             # 내트 ÷ log 2 = 비트
    assert math.isclose(math.log(26) / math.log(2), math.log2(26))


def test_last_is_easier():                       # 끝 글자가 덜 고르게 → 엔트로피가 작아요
    assert h_last < h_first
