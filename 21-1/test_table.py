import numpy as np

from table import read_csv

t = read_csv("cafe.csv")


def test_columns_are_arrays():                   # 숫자 열은 실수 · 글자 열은 글자
    assert len(t) == 180
    assert t["cups"].dtype.kind == "f" and t["menu"].dtype.kind == "U"


def test_blanks_become_nan():                    # 빈칸 4개 → nan 4개
    assert np.isnan(t["temp"]).sum() == 4


def test_mask_picks_rows():                      # 참거짓 배열로 줄 고르기
    tea = t[t["menu"] == "tea"]
    assert len(tea) == 60 and (tea["menu"] == "tea").all()
