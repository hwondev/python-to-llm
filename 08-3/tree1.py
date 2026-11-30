from pathlib import Path


def show(folder, depth=0):
    for p in sorted(folder.iterdir()):
        if p.name.startswith("."):              # 숨은 파일은 건너뛰어요
            continue
        print("    " * depth + p.name)
        if p.is_dir():                          # 폴더면 그 안을 다시 보여 줘요
            show(p, depth + 1)


if __name__ == "__main__":
    show(Path("sample"))
