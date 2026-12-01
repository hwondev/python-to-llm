from pathlib import Path


def deepest(folder):
    most = 0
    for p in folder.iterdir():
        if p.is_dir():
            d = deepest(p)
            if d > most:                        # 지금까지보다 깊으면
                most = d                        # 새로 적어 둬요
    return most + 1


if __name__ == "__main__":
    print(deepest(Path("sample")))
    print(deepest(Path("sample/code/old")))
