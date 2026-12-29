"""ข้อ 2 — 27^(1/6) = 9^(1/4) = √3, so the value is (2√3)² = 12.

``check`` evaluates the powers."""

PARAMS = {'base': 3}
ANSWER = 12
VARIANTS = [{'base': 2}, {'base': 5}, {'base': 7}]


def solve(base=3):
    return 4 * base


def check(base=3):
    return ((base ** 3) ** (1 / 6) + (base ** 2) ** (1 / 4)) ** 2
