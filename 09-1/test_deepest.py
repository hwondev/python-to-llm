from pathlib import Path
from deepest import deepest


def test_sample():
    assert deepest(Path("sample")) == 3


def test_no_folder_inside():
    assert deepest(Path("sample/code/old")) == 1
