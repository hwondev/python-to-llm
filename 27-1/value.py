class Value:
    def __init__(self, data, prev=(), op=""):
        self.data = data                         # 값
        self.grad = 0.0                          # 맨 끝 손실을 이 값으로 미분한 것
        self.prev = prev                         # 나를 만든 값들
        self.op = op                             # 무슨 계산으로 만들었나
        self.back = lambda: None                 # 내 grad를 앞 값들에 나눠 주는 함수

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
