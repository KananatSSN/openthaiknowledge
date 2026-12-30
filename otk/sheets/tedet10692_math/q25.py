"""ข้อ 25 — 2² + 2² = 2³, 2³ + 2³ = 2⁴ and so on.

``check`` adds the numbers; m is the last power 10."""
PARAMS = {'m': 10}
ANSWER = 11
VARIANTS = [{'m': 14}]


def solve(m=10):
    return m + 1


def check(m=10):
    v, n = 4 + sum(2 ** k for k in range(2, m + 1)), 0
    while v % 2 == 0:
        v //= 2
        n += 1
    return n if v == 1 else None

