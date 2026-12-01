from pathlib import Path


def deepest(folder):
    most = 0                                    # 안에서 찾은 가장 깊은 겹 수
    for p in folder.iterdir():
        if p.is_dir():
            most = max(most, deepest(p))        # 폴더면 그 안을 다시 재요
    return most + 1                             # 나 자신이 한 겹 더


if __name__ == "__main__":
    print(deepest(Path("sample")))
    print(deepest(Path("sample/code/old")))
