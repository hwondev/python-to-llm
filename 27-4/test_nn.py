import random
from nn import Neuron, Layer, MLP


def test_neuron_parameters():                    # 입력 n개 → 무게 n개 + 편향 1개
    assert len(Neuron(5).parameters()) == 6


def test_layer_outputs():                        # 뉴런 3개 → 출력 3개
    assert len(Layer(2, 3)([1.0, 2.0])) == 3


def test_mlp_count():                            # 2 → 4 → 4 → 1 = 12 + 20 + 5
    assert len(MLP(2, [4, 4, 1]).parameters()) == 37


def test_training_lowers_loss():                 # 40걸음 뒤 손실이 줄어요
    random.seed(0)
    net = MLP(2, [4, 4, 1])
    xs = [[2.0, 1.0], [1.0, 2.5], [-1.0, -1.5], [-2.0, 0.5]]
    ys = [1.0, 1.0, -1.0, -1.0]
    losses = []
    for _ in range(40):
        L = sum((net(x)[0] - y) ** 2 for x, y in zip(xs, ys))
        L.backward()
        for p in net.parameters():
            p.data -= 0.05 * p.grad
        losses.append(L.data)
    assert losses[-1] < losses[0] / 10
