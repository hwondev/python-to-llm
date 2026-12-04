from models import answers

a_win = tie = 0
for _ in range(1_000):                           # 100문제 시험을 1,000번
    a, b = answers(0.80, 100).sum(), answers(0.83, 100).sum()
    a_win += a > b
    tie += a == b

if __name__ == "__main__":
    print("A 정확도 80% · B 정확도 83% · 100문제 시험 1,000번")
    print(f"B 승 {1_000 - a_win - tie}번  비김 {tie}번  A 승 {a_win}번")
