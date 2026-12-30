"""ข้อ 6 — 5 · 4 = 20.

``check`` lists the pairs; n is the number of stations."""
PARAMS = {'n': 5}
ANSWER = 20
VARIANTS = [{'n': 6}]


def solve(n=5):
    return n * (n - 1)


def check(n=5):
    return sum(a != b for a in range(n) for b in range(n))

