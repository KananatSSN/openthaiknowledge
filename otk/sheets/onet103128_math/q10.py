"""ข้อ 10 — 4 − x² ≥ 0 gives [−2, 2], and the root runs from 0 to 2, so the range is [1, 3].

The answer is the domain and the range. ``check`` scans x in steps of 1/100."""
import math

PARAMS = {'top': 3, 'square': 4}
ANSWER = '[-2, 2], [1, 3]'
VARIANTS = [{'top': 5}, {'square': 9}]


def solve(top=3, square=4):
    r = math.isqrt(square)
    return f'[{-r}, {r}], [{top - r}, {top}]'


def check(top=3, square=4):
    xs = [k / 100 for k in range(-1000, 1001) if 100 * 100 * square - k * k >= 0]
    ys = [top - math.sqrt(square - x * x) for x in xs]
    return f'[{min(xs):g}, {max(xs):g}], [{min(ys):g}, {max(ys):g}]'
