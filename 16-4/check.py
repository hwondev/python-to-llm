import numpy as np

from formulas import grad_dot, grad_lsq, grad_quad, grad_square
from grad import grad

rng = np.random.default_rng(0)                   # 시드 0 · 늘 같은 난수
x, a, b = rng.normal(size=3), rng.normal(size=3), rng.normal(size=3)
A = rng.normal(size=(3, 3))


def f_dot(x):
    return a @ np.array(x)


def f_square(x):
    x = np.array(x)
    return x @ x


def f_quad(x):
    x = np.array(x)
    return x @ (A @ x)


def f_lsq(x):
    r = A @ np.array(x) - b
    return r @ r


if __name__ == "__main__":
    cases = [("a · x", f_dot, grad_dot(a, x)),
             ("|x|²", f_square, grad_square(x)),
             ("x · (A @ x)", f_quad, grad_quad(A, x)),
             ("|A @ x - b|²", f_lsq, grad_lsq(A, b, x))]
    for name, f, formula in cases:
        diff = np.max(np.abs(grad(f, x) - formula))
        print(f"{name:13}  공식과 수치 미분의 차이 {diff:.1e}")
