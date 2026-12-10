"""ข้อ 17 — (x − 2)(x + 4) = 27 gives x² + 2x − 35 = 0, x = 5.

The answer is x. ``check`` searches."""

PARAMS = {'less': 2, 'more': 4, 'area': 27}
ANSWER = 5
VARIANTS = [{'area': 40}, {'more': 6, 'area': 20}, {'less': 1, 'area': 50}]


def solve(less=2, more=4, area=27):
    import math
    b = more - less
    c = -less * more - area
    x = (-b + math.sqrt(b * b - 4 * c)) / 2
    return round(x) if abs(x - round(x)) < 1e-9 else x


def check(less=2, more=4, area=27):
    return next(x for x in range(1, 1000) if (x - less) * (x + more) == area)
