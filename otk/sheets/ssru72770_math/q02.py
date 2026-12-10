"""ข้อ 2 — |x + y| = |x| + |y| ⇔ xy ≥ 0 (square both sides: 2xy = 2|xy|).

A proof item; the answer records the grid points (x, y) of −N…N (step 1/4) where the two statements disagree (none). ``solve`` uses
the characterisation; ``check`` tests both directly.
"""

from fractions import Fraction

PARAMS = {"N": 3}
ANSWER = ()
VARIANTS = [{"N": 1}, {"N": 2}, {"N": 5}]
NOTE = "A proof; recorded as the points where the two sides of the equivalence disagree (none)."


def _grid(N):
    return [Fraction(i, 4) for i in range(-4 * N, 4 * N + 1)]


def solve(N=3):
    return ()


def check(N=3):
    g = _grid(N)
    return tuple((x, y) for x in g for y in g if (abs(x + y) == abs(x) + abs(y)) != (x * y >= 0))
