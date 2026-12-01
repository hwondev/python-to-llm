import numpy as np

# 손으로 구한 그래디언트 공식 · 그래디언트는 x와 같은 모양


def grad_dot(a, x):                              # f(x) = a · x
    return a


def grad_square(x):                              # f(x) = x · x = |x|²
    return 2 * x


def grad_quad(A, x):                             # f(x) = x · (A @ x)
    return (A + A.T) @ x


def grad_lsq(A, b, x):                           # f(x) = |A @ x - b|²
    return 2 * A.T @ (A @ x - b)
