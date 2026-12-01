from deriv import derivative


def f(x, y):                                     # 15-4 과제 — 변수가 두 개인 함수
    return x**2 * y


if __name__ == "__main__":
    dx = derivative(lambda x: f(x, 3.0), 2.0)    # y = 3 고정, x만 움직이기
    dy = derivative(lambda y: f(2.0, y), 3.0)    # x = 2 고정, y만 움직이기
    print(f"x만 움직이기   {dx:.6f}   손 계산 2xy = {2 * 2.0 * 3.0}")
    print(f"y만 움직이기   {dy:.6f}   손 계산 x² = {2.0**2}")
