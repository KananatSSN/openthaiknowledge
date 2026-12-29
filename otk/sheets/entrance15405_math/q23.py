"""ข้อ 23 — g(1) = 2, h(2) = 1 and f(1) = 3.

``check`` writes the composite as one formula."""
PARAMS = {'x': 1}
ANSWER = 3
VARIANTS = [{'x': -2}]


def solve(x=1):
    g = x * x + 1
    h = 2 * g - 2 if g < 0 else 2 * g - 3
    return 3 * h


def check(x=1):
    return 6 * x * x - 3                        # x² + 1 is never negative
