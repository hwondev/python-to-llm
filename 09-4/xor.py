from vector import Vector
from matrix import Matrix
from layers import Linear, ReLU, Chain

net = Chain([
    Linear(Matrix([[1, 1], [1, 1]]), Vector([0, -1])),
    ReLU(),
    Linear(Matrix([[1, -2]]), Vector([0])),
])

if __name__ == "__main__":
    for x in [[0, 0], [0, 1], [1, 0], [1, 1]]:
        print(x, "→", net(Vector(x)))
