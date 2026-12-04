from mails import test
from naive import classify

if __name__ == "__main__":
    right = 0
    for text, y in test:                         # 학습에 안 쓴 메일로 시험
        p = classify(text)["스팸"]
        guess = "스팸" if p > 0.5 else "정상"
        right += guess == y
        print(f"P(스팸) = {float(p):.4f} → {guess}  (정답 {y})  {text}")
    print(f"맞힌 메일 {right}/{len(test)}")
