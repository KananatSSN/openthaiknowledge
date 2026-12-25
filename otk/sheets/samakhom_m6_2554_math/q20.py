"""ข้อ 20 — 10⁸⁴ = (10²⁸ + 8)(10⁵⁶ − 8·10²⁸ + 64) − 512, so the whole part ends in 63: 063.

``c`` is the 8. ``check`` divides."""
PARAMS = {'c': 8}
ANSWER = 63
VARIANTS = [{'c': 3}, {'c': 50}, {'c': 1}]


def solve(c):
    return (c * c - 1) % 1000


def check(c):
    return 10 ** 84 // (10 ** 28 + c) % 1000
