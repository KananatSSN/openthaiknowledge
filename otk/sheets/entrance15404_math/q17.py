"""ข้อ 17 — The mean height is (6·159 + 9·156)/15 = 157.2, so the mean weight is 142.2/3 = 47.4.

``check`` finds the weights of the two groups first."""
PARAMS = {'n': (6, 9)}
ANSWER = 47.4
VARIANTS = [{'n': (10, 5)}]


def solve(n=(6, 9)):
    return ((n[0] * 159 + n[1] * 156) / sum(n) - 15) / 3


def check(n=(6, 9)):
    w = [(159 - 15) / 3] * n[0] + [(156 - 15) / 3] * n[1]
    return sum(w) / len(w)
