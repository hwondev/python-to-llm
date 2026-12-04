from report import load
from tree import Tree
from xy import make_xy

NAME = ("기온", "주말")


def show(node, pad="", tag=""):                  # 나무를 글로 그리기 — 들여쓰기 = 깊이
    if "j" not in node:
        print(f"{pad}{tag}바쁠 확률 {node['p']:.2f} · {node['n']}일")
        return
    print(f"{pad}{tag}{NAME[node['j']]} {node['c']:g} 이상? · {node['n']}일")
    show(node["yes"], pad + "    ", "예 → ")
    show(node["no"], pad + "    ", "아니오 → ")


def leaves(node):                                # 잎의 개수
    return 1 if "j" not in node else leaves(node["yes"]) + leaves(node["no"])


if __name__ == "__main__":
    X, cups = make_xy(load()[0], "americano")
    y = (cups >= 50).astype(float)
    t = Tree(depth=3).fit(X, y)
    show(t.root)
    print(f"잎 {leaves(t.root)}개")
