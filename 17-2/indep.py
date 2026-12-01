from hw import exact


def independent(A, B):                           # P(A 그리고 B) = P(A) × P(B) ?
    both = exact(lambda a, b: A(a, b) and B(a, b))
    return both, exact(A) * exact(B), both == exact(A) * exact(B)


if __name__ == "__main__":
    left6 = lambda a, b: a == 6
    tests = [("오른쪽 짝수", lambda a, b: b % 2 == 0),
             ("합이 7     ", lambda a, b: a + b == 7),
             ("합이 12    ", lambda a, b: a + b == 12)]
    for name, B in tests:
        both, prod, ok = independent(left6, B)
        print(f"왼쪽 6 · {name}  함께 {str(both):>4}  곱 {str(prod):>5}  독립 {ok}")
