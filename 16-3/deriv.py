import sys

from diff import central, forward

EPS = sys.float_info.epsilon                     # 2.2e-16 · 1.0과 그다음 실수 사이의 간격


def derivative(f, x, method="central"):          # 15단원의 수치 미분기
    scale = max(1.0, abs(x))                     # x가 크면 걸음도 같이 키워요
    if method == "forward":
        return forward(f, x, EPS ** (1 / 2) * scale)   # 약 1.5e-8
    return central(f, x, EPS ** (1 / 3) * scale)       # 약 6.1e-6
