# 06-3 · 06단원 결과물 — 바이그램 이름 생성기에 테스트 붙이기
import random

from bigram import names, chars, counts, make_name


def test_start_row():
    # "." 줄의 합 = 이름이 시작한 횟수 = 이름 수
    assert sum(counts[0]) == len(names)


def test_total_pairs():
    # 두 글자 이름은 ".서준."처럼 짝이 3개씩
    assert sum([sum(row) for row in counts]) == len(names) * 3


def test_made_names():
    random.seed(1)
    for _ in range(100):
        name = make_name()
        assert len(name) >= 1       # 빈 이름은 없어요
        assert "." not in name      # 끝 표시는 이름에 안 들어가요
        for ch in name:
            assert ch in chars      # 배운 글자만 써요


def test_same_seed():
    random.seed(2026)
    first = [make_name() for _ in range(5)]
    random.seed(2026)
    second = [make_name() for _ in range(5)]
    assert first == second
