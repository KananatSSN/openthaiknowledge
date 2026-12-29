"""ข้อ 26 — f · g = −1/(4x) → −1/16.

``check`` takes values on both sides of 4."""
PARAMS = {'c': 4}
ANSWER = -0.0625
TOL = 1e-6
VARIANTS = [{'c': 2}, {'c': -1}]


def solve(c=4):
    return -1 / c ** 2


def check(c=4):
    return sum((1 / x - 1 / c) / (x - c) for x in (c + 1e-5, c - 1e-5)) / 2
