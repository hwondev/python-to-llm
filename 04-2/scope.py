# 04-2 · 이름은 어디에 사나 — 함수 안에서 만든 이름은 함수 안에서만
x = "밖의 x"


def show():
    x = "show 안의 x"
    print("show 안에서:", x)


show()
print("밖에서:", x)
