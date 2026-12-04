from fractions import Fraction

from expect import E
from rv import die, total
from var import Var

mean2 = {Fraction(s, 2): p for s, p in total.items()}     # 두 번 던진 평균의 분포

if __name__ == "__main__":
    print("한 번     E =", E(die), "  Var =", Var(die))
    print("두 번 합   E =", E(total), "  Var =", Var(total), "= 2 ×", Var(die))
    print("두 번 평균 E =", E(mean2), "  Var =", Var(mean2), "=", Var(die), "÷ 2")
