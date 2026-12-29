"""ข้อ 12 — Q(2, 2), R(1/2, 7/2), radius 5/2: the constant is 1/4 + 1 − 25/4 = −5.

``check`` finds Q as the middle of P and its mirror image."""
PARAMS = {'px': -1}
ANSWER = -5
VARIANTS = [{'px': 1}]


def solve(px=-1):
    q = (px + 5) / 2
    x, y = (px + q) / 2, (5 + q) / 2
    return 1 / 4 + 1 - (x - 1 / 2) ** 2 - (y - 1) ** 2


def check(px=-1):
    x, y = (3 * px + 5) / 4, (3 * 5 + px) / 4
    return -(x * x - x + y * y - 2 * y)
