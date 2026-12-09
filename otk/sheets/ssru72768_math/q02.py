"""ข้อ 2 — |x + y| = |x − y| ⇒ x|y| + y|x| = 0: squaring gives 4xy = 0, so x = 0 or y = 0.

A proof item; the answer records the largest |x|y| + y|x|| over the grid points meeting the hypothesis (0). ``solve`` uses x = 0 or
y = 0; ``check`` tests the hypothesis directly over −N…N, step 1/4.
"""

from fractions import Fraction

PARAMS = {"N": 3}
ANSWER = 0.0
VARIANTS = [{"N": 1}, {"N": 2}, {"N": 5}]
NOTE = "A proof; recorded as the largest |x|y| + y|x|| where |x + y| = |x − y| (0)."


def _grid(N):
    return [Fraction(i, 4) for i in range(-4 * N, 4 * N + 1)]


def solve(N=3):
    g = _grid(N)
    return float(max(abs(x * abs(y) + y * abs(x)) for x in g for y in g if x == 0 or y == 0))


def check(N=3):
    g = _grid(N)
    return float(max(abs(x * abs(y) + y * abs(x)) for x in g for y in g if abs(x + y) == abs(x - y)))
