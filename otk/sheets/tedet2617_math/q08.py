"""ข้อ 8 — 5 + 9.

``check`` finds the missing parts; b is the 9."""
PARAMS = {'b': 9}
ANSWER = 14
VARIANTS = [{'b': 7}]


def solve(b=9):
    return 5 + (5 * b - 4 * b)


def check(b=9):
    square = next(v for v in range(99) if 5 * (b - 1) + v == 5 * b)
    circle = next(v for v in range(99) if b + b + b + b + v == 5 * b)
    return square + circle

