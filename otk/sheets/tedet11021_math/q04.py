"""ข้อ 4 — 8 to 13.

``check`` tests fractions; d is the denominator."""
PARAMS = {'d': 7}
ANSWER = 6
VARIANTS = [{'d': 8}]


def solve(d=7):
    return 2 * d - d - 1


def check(d=7):
    return sum(1 < n / d < 2 for n in range(1, 99))

