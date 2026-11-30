from pathlib import Path
from tree import visible


def find(folder, suffix):
    found = []
    for p in visible(folder):
        if p.is_dir():
            found = found + find(p, suffix)     # 폴더면 그 안을 다시 찾아요
        elif p.suffix == suffix:
            found = found + [p]
    return found


if __name__ == "__main__":
    for p in find(Path("sample"), ".txt"):
        print(p)
