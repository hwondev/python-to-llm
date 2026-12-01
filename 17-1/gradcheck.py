import numpy as np

from grad import grad


def gradcheck(f, formula, p, tol=1e-6):          # 손으로 구한 공식 = 수치 미분?
    num = grad(f, p)
    mine = np.array(formula(p))
    err = np.max(np.abs(num - mine)) / max(1.0, np.max(np.abs(num)))
    return err < tol, err


if __name__ == "__main__":
    from formulas import grad_square
    from loss import ce_grad, cross_entropy
    from softmax import softmax

    rng = np.random.default_rng(0)
    z = rng.normal(size=5)                       # 아무 점 하나
    checks = [
        ("ce_grad", lambda q: cross_entropy(q, 2), lambda q: ce_grad(q, 2)),
        ("grad_square", lambda q: np.dot(q, q), grad_square),
        ("softmax", lambda q: cross_entropy(q, 2), softmax),   # - y를 빠뜨린 공식
    ]
    for name, f, formula in checks:
        ok, err = gradcheck(f, formula, z)
        print(f"{name:12}  {'통과' if ok else '실패'}   오차 {err:.1e}")
