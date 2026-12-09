"""ข้อ 2 — y = k/x with k = 6·(−4) = −24, so y(3) = −8.

The answer is y. ``check`` scales by the ratio of the x values."""

PARAMS = {'y0': 6, 'x0': -4, 'x1': 3}
ANSWER = -8.0
VARIANTS = [{'x1': 2}, {'x1': -8}, {'y0': 5, 'x0': 6, 'x1': 10}]


def solve(y0=6, x0=-4, x1=3):
    return y0 * x0 / x1


def check(y0=6, x0=-4, x1=3):
    return y0 * (x0 / x1)
