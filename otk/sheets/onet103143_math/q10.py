"""ข้อ 10 — f(x) = −(x − 2)(x + 1) is at least 0 on [−1, 2]; the vertex (1/2, 9/4) is in quadrant 1 and there is no least value.

The answer lists the right options by number. ``check`` scans values of f."""
from fractions import Fraction

PARAMS = {'b': 1, 'c': 2}
ANSWER = '1'
VARIANTS = [{'b': -2, 'c': 1}, {'b': 0, 'c': 4}]


def solve(b=1, c=2):
    h, k = Fraction(b, 2), c + Fraction(b * b, 4)
    at_ends = (-1 - b + c, -4 + 2 * b + c)      # the graph opens down, so the ends decide option 1
    options = (min(at_ends) >= 0, h < 0 < k, k == 2, False)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t) or 'ไม่มี'


def check(b=1, c=2):
    grid = [Fraction(n, 8) for n in range(-80, 81)]
    f = {x: -x * x + b * x + c for x in grid}
    top = max(f, key=f.get)
    options = (all(f[x] >= 0 for x in grid if -1 <= x <= 2), top < 0 < f[top], f[top] == 2, min(f.values()) == 2)
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t) or 'ไม่มี'
