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
        out = Value(self.data + other.data, (self, other), "+")
        def back():                              # 더하기: 받은 grad를 그대로
            self.grad += out.grad
            other.grad += out.grad
        out.back = back
        return out

    def __sub__(self, other):
        out = Value(self.data - other.data, (self, other), "-")
        def back():                              # 빼기: 뒤쪽은 부호를 바꿔서
            self.grad += out.grad
            other.grad -= out.grad
        out.back = back
        return out

    def __mul__(self, other):
        out = Value(self.data * other.data, (self, other), "*")
        def back():                              # 곱하기: 상대 값을 곱해서
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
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
