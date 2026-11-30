# 06-1 · 첫 테스트 — uv run pytest로 실행해요
from leap import is_leap


def test_every_4_years():
    assert is_leap(2024)
    assert not is_leap(2023)


def test_century():
    assert not is_leap(1900)


def test_every_400_years():
    assert is_leap(2000)
