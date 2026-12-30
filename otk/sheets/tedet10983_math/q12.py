"""ข้อ 12 — 2 1/5 to 2 4/5.

``check`` looks at the fifths; d is the denominator."""
PARAMS = {'d': 5}
ANSWER = 4
VARIANTS = [{'d': 7}]


def solve(d=5):
    return d - 1


def check(d=5):
    return len([n for n in range(9 * d) if 2 * d < n < 3 * d])

