import numpy as np

from gradcheck import gradcheck
from loss import ce_grad, cross_entropy
from softmax import softmax

if __name__ == "__main__":
    z = np.array([1.0, 2.0, 3.0])                # 정답 k = 2 (맨 뒤 단어)
    print("확률         =", np.round(softmax(z), 4))
    print("손실         =", round(cross_entropy(z, 2), 4))
    print("그래디언트   =", np.round(ce_grad(z, 2), 4))
    print("gradcheck    =", gradcheck(lambda q: cross_entropy(q, 2), lambda q: ce_grad(q, 2), z)[0])
    print("z + 5의 손실 =", round(cross_entropy(z + 5, 2), 4))
    print("k = 0의 손실 =", round(cross_entropy(z, 0), 4))
