from deriv import derivative


def partial(f, p, i):                            # i번째 변수만 움직이고, 나머지는 고정
    def along(t):
        q = list(p)                              # p는 그대로 두고 복사본만 바꿔요
        q[i] = t
        return f(q)
    return derivative(along, p[i])


def g(p):
    x, y = p
    return x**2 + 3 * x * y + y**3


if __name__ == "__main__":
    p = [1.0, 2.0]
    print(f"x로 편미분   {partial(g, p, 0):.6f}   손 계산 2x + 3y = {2 * 1.0 + 3 * 2.0}")
    print(f"y로 편미분   {partial(g, p, 1):.6f}   손 계산 3x + 3y² = {3 * 1.0 + 3 * 2.0**2}")
