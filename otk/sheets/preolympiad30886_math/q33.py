"""ข้อ 33 — x³: 2 − 9 = −a gives a = 7; x: 8 + b = 10 gives b = 2; a − b = 5.

The right side is (x + 1)(2x³ + mx² − (m + 1)x + b), which keeps the −x² term. ``check`` puts in values."""

PARAMS = {'m': -9}
ANSWER = 5
VARIANTS = [{'m': -5}, {'m': 3}, {'m': -12}]


def solve(m=-9):
    a = -(2 + m)
    b = 10 + m + 1
    return a - b


def check(m=-9):
    def gap(x, a, b):
        return 2 * x ** 4 - a * x ** 3 - x * x + 10 * x + b - (x + 1) * (2 * x ** 3 + m * x * x - (m + 1) * x + b)

    return next(a - b for a in range(-40, 41) for b in range(-40, 41)
                if all(gap(x, a, b) == 0 for x in (1, 2, 3)))
