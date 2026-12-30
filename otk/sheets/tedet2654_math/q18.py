"""ข้อ 18 — 1 + 2 · 54.

``check`` fills both arms; n is the 10th figure."""
PARAMS = {'n': 10}
ANSWER = 109
VARIANTS = [{'n': 7}]


def solve(n=10):
    return n * (n + 1) - 1


def check(n=10):
    up = list(range(1, n + 1))
    right = list(range(2, n + 1))
    return sum(up) + sum(right)

