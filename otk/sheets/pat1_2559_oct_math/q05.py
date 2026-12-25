"""ข้อ 5 — 3x ≥ 0, so x ≥ 0 and 2x + 3 = 3x: x = 3. Only { |x + 2| ≥ 2|x − 3| } holds it.

The equation is |x + a| + |x + b| = mx with a, b > 0. The answer lists the choices containing the root. ``solve`` uses the
sets as intervals; ``check`` bisects and tests the printed conditions."""
from fractions import Fraction

PARAMS = {'a': 1, 'b': 2, 'm': 3}
ANSWER = (1,)
VARIANTS = [{'m': 4}, {'b': 5}, {'b': 9, 'm': 3}, {'m': 5}]


def solve(a, b, m):
    x = Fraction(a + b, m - 2)
    sets = (Fraction(4, 3) <= x <= 8, 0 < x < 3, x < 1 or x > 4, 1 < x < 2, x >= 5)
    return tuple(i for i, t in enumerate(sets, 1) if t)


def check(a, b, m):
    lo, hi = -100.0, 100.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if abs(x + a) + abs(x + b) > m * x else (lo, x)
    x = round(lo, 9)
    tests = (abs(x + 2) >= 2 * abs(x - 3), 0 < abs(x) < 3, abs(5 - 2 * x) > 3, (x - 1) * (x - 2) < 0, (x + 1) * (x - 5) >= 0)
    return tuple(i for i, t in enumerate(tests, 1) if t)
