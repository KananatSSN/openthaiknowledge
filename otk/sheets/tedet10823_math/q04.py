"""ข้อ 4 — The slopes a/3 and 1 are equal.

``check`` looks for the value without a common point; b is the 3."""
PARAMS = {'b': 3}
ANSWER = 3
VARIANTS = [{'b': 5}]


def solve(b=3):
    return b


def check(b=3):
    return next(a for a in range(-50, 51) if a * -1 - 1 * -b == 0 and a * 4 != -2)

