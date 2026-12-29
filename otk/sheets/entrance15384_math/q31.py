"""ข้อ 31 — (3, 2) · (−5, k − 1) = 0 gives k = 8.5.

``check`` tries halves in Pythagoras' rule."""
PARAMS = {'x': -1}
ANSWER = 8.5
VARIANTS = [{'x': 2}, {'x': 6}]


def solve(x=-1):
    return 1 - 3 * (x - 4) / 2


def check(x=-1):
    return next(k / 2 for k in range(-100, 101) if 13 + (x - 4) ** 2 + (k / 2 - 1) ** 2 == (x - 7) ** 2 + (k / 2 - 3) ** 2)
