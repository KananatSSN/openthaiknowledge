"""ข้อ 4 — Iₙ = 2n + 21.

``check`` subtracts the values; n is the 20."""
PARAMS = {'n': 20}
ANSWER = 61
VARIANTS = [{'n': 15}]


def solve(n=20):
    return 2 * n + 21


def check(n=20):
    def s(k):
        return k * k + 20 * k + 300
    return s(n + 1) - s(n)

