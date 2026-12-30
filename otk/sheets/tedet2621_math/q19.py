"""ข้อ 19 — 1 + 6, …, 6 + 1.

``check`` tries all shares; n is the 7 sweets."""
PARAMS = {'n': 7}
ANSWER = 6
VARIANTS = [{'n': 10}]


def solve(n=7):
    return n - 1


def check(n=7):
    return sum(a + b == n for a in range(1, n) for b in range(1, n))

