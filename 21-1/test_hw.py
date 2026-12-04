from adam import adam
from beta import steps_to_bottom
from bowl2 import grad
from hw import p0, tilted_grad


def steps(g, lr):
    return steps_to_bottom(adam(g, p0, lr, 5000))


def test_bigger_rate_fewer_steps():              # 학습률 0.1 → 0.3 → 1.0, 걸음이 줄어요
    assert steps(grad, 0.1) > steps(grad, 0.3) > steps(grad, 1.0)


def test_tilted_bowl_is_slower():                # 축을 따라 길쭉하지 않으면 덜 도와줘요
    assert steps(tilted_grad, 0.3) > steps(grad, 0.3)
