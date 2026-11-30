import fib
import fib_memo
import fib_cache
from moves import count_moves

def test_small():
    assert [fib_memo.fib(n) for n in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]

def test_same_answers():
    for n in range(20):
        assert fib.fib(n) == fib_memo.fib(n) == fib_cache.fib(n)

def test_moves():
    for n in range(1, 11):
        assert count_moves(n) == 2 ** n - 1
