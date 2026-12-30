"""ข้อ 3 — 420 = 4 · 5 · 21, so a must be a multiple of 21.

``check`` divides until the remainder is 0; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 4
VARIANTS = [{'n': 200}]


def solve(n=100):
    return n // 21


def check(n=100):
    return sum(a * 10 ** 30 % 420 == 0 for a in range(1, n + 1))

