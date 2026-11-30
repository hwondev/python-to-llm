from pathlib import Path
from tree import visible


def count_files(folder):
    total = 0
    for p in visible(folder):
        if p.is_dir():
            total = total + count_files(p)      # 폴더면 그 안을 다시 세요
        else:
            total = total + 1
    return total


def total_size(folder):
    total = 0
    for p in visible(folder):
        if p.is_dir():
            total = total + total_size(p)
        else:
            total = total + p.stat().st_size
    return total


if __name__ == "__main__":
    print(count_files(Path("sample")), "개")
    print(total_size(Path("sample")), "바이트")
