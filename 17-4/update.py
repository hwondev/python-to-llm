from bayes import positive, posterior, prior

if __name__ == "__main__":
    p = prior
    for k in range(1, 4):                        # 양성이 연달아 나오면
        p = posterior(p, positive)               # 방금 사후가 다음 사전
        print(f"양성 {k}번   P(병) = {p['병']} = {float(p['병']):.4f}")
    neg = {h: 1 - q for h, q in positive.items()}    # 음성이 나올 확률
    p = posterior(posterior(prior, positive), neg)
    print(f"양성 → 음성  P(병) = {p['병']} = {float(p['병']):.4f}")
