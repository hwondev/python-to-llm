from pathlib import Path


def visible(folder):
    items = []
    for p in sorted(folder.iterdir()):
        if not p.name.startswith("."):
            items.append(p)
    return items


def tree(folder, prefix=""):
    items = visible(folder)
    for p in items:
        last = p == items[-1]                   # 이 폴더의 마지막 칸인가요?
        print(prefix + ("└── " if last else "├── ") + p.name)
        if p.is_dir():
            tree(p, prefix + ("    " if last else "│   "))


if __name__ == "__main__":
    print("sample")
    tree(Path("sample"))
