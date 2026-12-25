"""ข้อ 27 — A: 2ˣ(2·2ˣ − 1)(2ˣ − 8) = 0, x = −1 or 3. B: x² + 3x ≥ 0 and 2x² = 8 or 6x = −8, which leaves x = 2. The sum is 4.

The 8 in B is ``k``. ``check`` scans both printed equations."""
import math
from fractions import Fraction

PARAMS = {'k': 8}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 32}, {'k': 50}]


def solve(k):
    B = {math.sqrt(k / 2), -math.sqrt(k / 2), float(Fraction(-k, 6))}
    B = {x for x in B if x * x + 3 * x >= -1e-12}
    return sum({-1.0, 3.0} | B)


def check(k):
    def roots(g, lo, hi):
        n = 8000
        xs = [lo + (hi - lo) * (j + 0.37) / n for j in range(n)]
        out = []
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                out.append(a)
        return out
    found = roots(lambda x: 2 ** (3 * x + 1) - 17 * 2 ** (2 * x) + 2 ** (x + 3), -10, 10)
    for x in roots(lambda x: abs(x * x - 3 * x - k) - x * x - 3 * x, -20, 20):
        if all(abs(x - y) > 1e-6 for y in found):
            found.append(x)
    return sum(found)
