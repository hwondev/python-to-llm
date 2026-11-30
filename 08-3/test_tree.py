from pathlib import Path
from count import count_files
from find import find


def test_count():
    assert count_files(Path("sample")) == 7


def test_find():
    names = [p.name for p in find(Path("sample"), ".py")]
    assert names == ["bigram.py", "freq.py", "v1.py"]
