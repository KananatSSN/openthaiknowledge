"""ข้อ 5 — equal: 6x² + 30x − 24 = 0, sum −5; opposite: 2x² + 20x − 18 = 0, sum −10. Together −15.

``p`` is the 3 of x + 3. ``check`` finds the four roots by bisection."""
from fractions import Fraction

PARAMS = {'p': 3}
ANSWER = -15
VARIANTS = [{'p': 1}, {'p': 2}, {'p': 4}]


def solve(p):
    return Fraction(-(p + 12), 3) + p - 13


def check(p):
    g = lambda x: abs((2 * x - 1) * (x + p)) - abs((x + 7) * (3 - 4 * x))
    xs = [-40.003 + k / 40 for k in range(3200)]
    out = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            out.append(a)
    return sum(out) if len(out) == 4 else None
