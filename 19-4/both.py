from kl import kl

coin, fair_coin = [0.7, 0.3], [0.5, 0.5]
fair, bent = [1 / 6] * 6, [0.5, 0.2, 0.1, 0.1, 0.05, 0.05]
two, three = [0.5, 0.5, 0.0], [1 / 3] * 3       # 세 번째 결과가 없는 데이터 · 셋 다 있다는 모델

if __name__ == "__main__":
    print(f"동전    KL(0.7 ‖ 0.5) {kl(coin, fair_coin):.4f}   KL(0.5 ‖ 0.7) {kl(fair_coin, coin):.4f}")
    print(f"주사위  KL(공정 ‖ 찌그러진) {kl(fair, bent):.4f}   KL(찌그러진 ‖ 공정) {kl(bent, fair):.4f}")
    print(f"0 있음  KL(둘 ‖ 셋) {kl(two, three):.4f}   KL(셋 ‖ 둘) {kl(three, two)}")
