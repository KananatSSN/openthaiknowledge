"""ข้อ 7 — 0 is a limit point of A = {a + 1/n : n ∈ N} (a = 0): by the Archimedean property each (−ε, ε) holds 1/n for n > 1/ε.

A "show that" item; the answer records A's limit point (a). ``solve`` names it; ``check`` takes, for ε = 10⁻³, 10⁻⁶, 10⁻⁹, the point of A
given by n = ⌊1/ε⌋ + 2 and confirms it lies within ε of the candidate grid point nearest the tail, and is distinct from it.
"""

from fractions import Fraction

PARAMS = {"a": 0.0}
ANSWER = 0.0
VARIANTS = [{"a": 2.0}, {"a": -1.5}, {"a": 0.25}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the limit point of A."


def solve(a=0.0):
    return a


def check(a=0.0):
    a = Fraction(a)
    grid = [Fraction(i, 4) for i in range(-40, 41)]
    tail = a + Fraction(1, 10 ** 9)
    p = min(grid, key=lambda g: abs(g - tail))
    for k in (3, 6, 9):
        eps = Fraction(1, 10 ** k)
        x = a + Fraction(1, int(1 / eps) + 2)
        if not 0 < abs(x - p) < eps:
            return None
    return float(p)
