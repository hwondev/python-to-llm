import math


def wrap(x):                                     # 보통 숫자면 Value로 감싸요
    return x if isinstance(x, Value) else Value(x)


class Value:
    def __init__(self, data, prev=(), op="", name=""):
        self.data = data                         # 값
        self.grad = 0.0                          # 맨 끝 손실을 이 값으로 미분한 것
        self.prev = prev                         # 나를 만든 값들
        self.op = op                             # 무슨 계산으로 만들었나
        self.back = lambda: None                 # 내 grad를 앞 값들에 나눠 주는 함수
        self.name = name                         # 찍어 볼 때 쓰는 이름

    def __repr__(self):
        return f"Value({self.data}, grad={self.grad})"

    def __add__(self, other):
        other = wrap(other)                      # 숫자가 와도 Value로
        out = Value(self.data + other.data, (self, other), "+")
        def back():                              # 더하기: 받은 grad를 그대로
            self.grad += out.grad
            other.grad += out.grad
        out.back = back
        return out

    def __sub__(self, other):
        other = wrap(other)
        out = Value(self.data - other.data, (self, other), "-")
        def back():                              # 빼기: 뒤쪽은 부호를 바꿔서
            self.grad += out.grad
            other.grad -= out.grad
        out.back = back
        return out

    def __mul__(self, other):
        other = wrap(other)
        out = Value(self.data * other.data, (self, other), "*")
        def back():                              # 곱하기: 상대 값을 곱해서
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out.back = back
        return out

    def __radd__(self, other):                   # 2 + a → a + 2
        return self + other

    def __rsub__(self, other):                   # 2 - a → Value(2) - a
        return wrap(other) - self

    def __rmul__(self, other):                   # 2 * a → a * 2
        return self * other

    def __pow__(self, k):                        # k는 보통 숫자
        out = Value(self.data ** k, (self,), f"**{k}")
        def back():                              # x의 k제곱 → k × x의 (k - 1)제곱
            self.grad += k * self.data ** (k - 1) * out.grad
        out.back = back
        return out

    def __truediv__(self, other):                # a / b = a × b의 -1제곱
        return self * wrap(other) ** -1

    def __rtruediv__(self, other):               # 2 / a → Value(2) / a
        return wrap(other) / self

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,), "tanh")
        def back():                              # tanh → 1 - t × t
            self.grad += (1 - t * t) * out.grad
        out.back = back
        return out

    def exp(self):                               # 27-3 과제 ②
        out = Value(math.exp(self.data), (self,), "exp")
        def back():                              # 미분해도 자기 자신 → out.data
            self.grad += out.data * out.grad
        out.back = back
        return out

    def backward(self):                          # 순서를 스스로 찾아 거꾸로 전하기
        order = topo(self)
        for v in order:
            v.grad = 0.0                         # 지난번 grad 지우기
        self.grad = 1.0
        for v in reversed(order):                # 끝에서 앞으로
            v.back()


def topo(root):                                  # 부모가 언제나 자식보다 앞에 오는 줄
    order, seen = [], set()
    def visit(v):
        if v not in seen:
            seen.add(v)
            for p in v.prev:                     # 부모부터 먼저 줄에 세우고
                visit(p)
            order.append(v)                      # 그다음에 나
    visit(root)
    return order
