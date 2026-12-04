import numpy as np

from kernel import phi
from kkt import fit as fit_x
from ksvm import fit, poly, score
from lift import Z, y
from ring import R, Ry


def test_phi_is_kernel():                        # φ(x)·φ(z) = (x·z + 1)²
    rng = np.random.default_rng(0)
    for x, z in rng.normal(size=(5, 2, 2)):
        assert np.isclose(phi(x) @ phi(z), poly(x[None], z[None])[0, 0])


def test_same_as_lift():                         # 커널 표로 풀어도 (x, x²)로 푼 답과 같아요
    w, b, a = fit_x(Z, y)
    a2, b2 = fit(Z @ Z.T, y)
    assert np.allclose(a, a2) and np.isclose(b, b2)


def test_ring_separated():                       # 가운데 −1 · 바깥 +1을 모두 1 이상으로
    K = poly(R, R)
    a, b = fit(K, Ry)
    assert np.all(Ry * score(K, a, Ry, b) > 1 - 1e-9) and np.all(a >= 0)
