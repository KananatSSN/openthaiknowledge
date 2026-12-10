"""ข้อ 1.1 — for −2 ≤ x < 0, 2 − 5x runs over (2, 12], so (2 − 5x)/3 lies in (2/3, 4] (option 2).

The answer is (low, high, low closed, high closed). ``check`` scans x."""

from fractions import Fraction

PARAMS = {'lo': -2, 'hi': 0, 'a': 2, 'b': -5, 'd': 3}
ANSWER = (0.6666666666666666, 4.0, False, True)
VARIANTS = [{'lo': -4}, {'a': 5}, {'d': 5}]
TOL = 1e-9


def solve(lo=-2, hi=0, a=2, b=-5, d=3):
    f = lambda x: Fraction(a + b * x, d)
    return (float(f(hi)), float(f(lo)), False, True)


def check(lo=-2, hi=0, a=2, b=-5, d=3):
    xs = [lo + (hi - lo) * i / 100000 for i in range(100000)]      # lo included, hi excluded
    vals = [(a + b * x) / d for x in xs]
    edge_hi = (a + b * hi) / d                                      # value approached as x → hi
    assert all(v > edge_hi for v in vals) and min(vals) - edge_hi < 1e-3
    return (edge_hi, max(vals), False, abs(max(vals) - (a + b * lo) / d) < 1e-12)
