from fractions import Fraction


def posterior(prior, like):                      # 베이즈 정리 — 사전 × 가능도, 합이 1이 되게
    joint = {h: prior[h] * like[h] for h in prior}   # 함께 일어날 확률
    total = sum(joint.values())                  # 증거의 확률 P(양성)
    return {h: p / total for h, p in joint.items()}


prior = {"병": Fraction(1, 100), "건강": Fraction(99, 100)}      # 100명 중 1명
positive = {"병": Fraction(99, 100), "건강": Fraction(5, 100)}   # 양성이 나올 확률


if __name__ == "__main__":
    joint = {h: prior[h] * positive[h] for h in prior}
    print("함께   " + "  ".join(f"{h} {p}" for h, p in joint.items()))
    print("P(양성) =", sum(joint.values()))
    post = posterior(prior, positive)
    print("P(병 | 양성) =", post["병"], "=", f"{float(post['병']):.4f}")
