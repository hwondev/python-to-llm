from fact import fact, fact_loop
from total import total

def test_fact():
    assert fact(1) == 1
    assert fact(5) == 120

def test_fact_same_as_loop():
    for n in range(1, 30):
        assert fact(n) == fact_loop(n)

def test_total():
    assert total([]) == 0
    assert total([3, 1, 4, 1, 5]) == 14
