import numpy as np

from check import A, a, b, f_dot, f_lsq, f_quad, f_square, x
from formulas import grad_dot, grad_lsq, grad_quad, grad_square
from grad import grad
from lsq import A as A13, y as y13


def test_formulas_match_numeric():
    for f, formula in [(f_dot, grad_dot(a, x)), (f_square, grad_square(x)),
                       (f_quad, grad_quad(A, x)), (f_lsq, grad_lsq(A, b, x))]:
        assert np.allclose(grad(f, x), formula, atol=1e-6)


def test_symmetric_quad_is_2Ax():
    S = A + A.T                                  # 대칭 행렬
    assert np.allclose(grad_quad(S, x), 2 * S @ x)


def test_lsq_gradient_is_zero_at_answer():
    best = np.linalg.solve(A13.T @ A13, A13.T @ y13)
    assert np.allclose(grad_lsq(A13, y13, best), 0)
