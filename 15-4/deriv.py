import sys

from diff import central, forward

EPS = sys.float_info.epsilon                     # 2.2e-16 · 1.0과 그다음 실수 사이의 간격


def derivative(f, x, method="central"):          # 15단원의 수치 미분기
    scale = max(1.0, abs(x))                     # x가 크면 걸음도 같이 키워요
    if method == "forward":
        return forward(f, x, EPS ** (1 / 2) * scale)   # 약 1.5e-8
    return central(f, x, EPS ** (1 / 3) * scale)       # 약 6.1e-6


if __name__ == "__main__":
    import math
    for x in (1.0, 1e6, 1e12):
        true = 0.5 / math.sqrt(x)                # √x의 진짜 기울기
        fixed = abs(central(math.sqrt, x) - true) / true
        tool = abs(derivative(math.sqrt, x) - true) / true
        print(f"x = {x:.0e}   h 고정 {fixed:.0e}   derivative {tool:.0e}")
