import math

from bigram import chars, model
from names import names
from score import avg_surprise, perplexity


def test_even():                                 # 고르게 n갈래 → 퍼플렉서티 n
    n = len(chars)
    even = [[1 / n] * n for _ in range(n)]
    assert math.isclose(perplexity(avg_surprise(even, names)), n)


def test_bigram_beats_even():                    # 앞 글자를 보면 덜 놀라요
    n = len(chars)
    even = [[1 / n] * n for _ in range(n)]
    assert avg_surprise(model(names), names) < avg_surprise(even, names)
