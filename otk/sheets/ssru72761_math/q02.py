"""ข้อ 2 — x + |y| = |x| + y ⇒ xy ≥ 0: the hypothesis says x − |x| = y − |y|, i.e. min(x, 0) = min(y, 0), so x, y < 0 together or both ≥ 0.

A proof item; the answer records the least xy over the points of the grid −N…N (step 1/4) meeting the hypothesis (0). ``solve`` uses the
characterisation (x, y both negative and equal, or both ≥ 0); ``check`` tests the hypothesis directly.
"""

from fractions import Fraction

PARAMS = {"N": 3}
ANSWER = 0.0
VARIANTS = [{"N": 1}, {"N": 2}, {"N": 5}]
NOTE = "A proof; recorded as the least xy over the grid points satisfying x + |y| = |x| + y (0, so xy ≥ 0)."


def _grid(N):
    return [Fraction(i, 4) for i in range(-4 * N, 4 * N + 1)]


def solve(N=3):
    g = _grid(N)
    return float(min([x * x for x in g if x < 0] + [x * y for x in g for y in g if x >= 0 and y >= 0]))


def check(N=3):
    g = _grid(N)
    return float(min(x * y for x in g for y in g if x + abs(y) == abs(x) + y))
