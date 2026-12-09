"""ข้อ 2 — |2x − y| = |x − 2y| ⇒ |x + y| ≤ 2|x|: squaring gives 3x² = 3y², so y = ±x and |x + y| is 2|x| or 0.

A proof item; the answer records the largest |x + y| − 2|x| over the grid points meeting the hypothesis (0). ``solve`` uses y = ±x;
``check`` tests the hypothesis directly over −N…N, step 1/4.
"""

from fractions import Fraction

PARAMS = {"N": 3}
ANSWER = 0.0
VARIANTS = [{"N": 1}, {"N": 2}, {"N": 5}]
NOTE = "A proof; recorded as the largest |x + y| − 2|x| where |2x − y| = |x − 2y| (0, so the claim holds and is sharp)."


def _grid(N):
    return [Fraction(i, 4) for i in range(-4 * N, 4 * N + 1)]


def solve(N=3):
    return float(max(abs(x + y) - 2 * abs(x) for x in _grid(N) for y in (x, -x)))


def check(N=3):
    g = _grid(N)
    return float(max(abs(x + y) - 2 * abs(x) for x in g for y in g if abs(2 * x - y) == abs(x - 2 * y)))
