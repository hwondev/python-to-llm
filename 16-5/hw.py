import numpy as np

from grad import grad

a = np.array([1.0, -2.0, 3.0])


def f(x):                                        # |x|² + a · x
    x = np.array(x)
    return x @ x + a @ x


def grad_f(x):                                   # 공식: 2x + a
    return 2 * np.array(x) + a


if __name__ == "__main__":
    p = np.array([1.0, 1.0, 1.0])
    print("공식 2x + a     =", grad_f(p))
    print("수치 미분 확인  =", np.allclose(grad_f(p), grad(f, p)))
    bottom = -a / 2                              # 2x + a = 0 → x = -a/2
    print("바닥 x          =", bottom)
    print("바닥의 f        =", f(bottom))
    print("바닥의 grad가 0 =", np.allclose(grad(f, bottom), 0, atol=1e-6))
