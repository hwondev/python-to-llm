from customers import X
from kmeans import kmeans
from look import show

C, lab = kmeans(X, 3)
show(X, lab, C)                                  # 소문자 = 손님 · 대문자 = 중심
