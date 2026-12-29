"""ข้อ 7 — x² + 1 has no real root, so 2x² − 6x + c needs a double root: 36 − 8c = 0 and c = 4.5, in (3, 6).

The answer is the option number of the interval. ``check`` completes the square."""
from fractions import Fraction

SPANS = ((0, 3), (3, 6), (6, 9), (9, 12))
PARAMS = {'a': 2, 'b': -6}
ANSWER = '2'
VARIANTS = [{'b': -8}, {'a': 1}]


def solve(a=2, b=-6):
    c = Fraction(b * b, 4 * a)
    return ', '.join(str(i) for i, (p, q) in enumerate(SPANS, 1) if p < c < q)


def check(a=2, b=-6):
    x = Fraction(-b, 2 * a)            # the lowest point of the graph must be on the axis
    c = -(a * x * x + b * x)
    return ', '.join(str(i) for i, (p, q) in enumerate(SPANS, 1) if p < c < q)
