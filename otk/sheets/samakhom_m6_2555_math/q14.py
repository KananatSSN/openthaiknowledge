"""ข้อ 14 — 5x + |x| at 0 has the first limit 10 but no derivative, so (1) is false; the other way round 5 + 5 = 10: (2) is true.

``both`` and ``one`` are the 10 and 5. The answer is ((1), (2)). ``check`` computes with sample functions."""
from fractions import Fraction

PARAMS = {'both': 10, 'one': 5}
ANSWER = (False, True)
VARIANTS = [{'one': 10}, {'both': 6, 'one': 3}, {'both': 0}]


def solve(both, one):
    return False, both == 2 * one


def check(both, one):
    H = [s * Fraction(1, 10 ** k) for k in range(3, 7) for s in (1, -1)]
    sides = lambda f: {(f(h) - f(-h)) / h for h in H}
    near = lambda f, v: all(abs((f(h) - f(0)) / h - v) <= 2 * abs(h) for h in H)
    first = second = True
    for bend in (lambda x: 0, abs, lambda x: x * x):
        f = lambda x: Fraction(both, 2) * x + bend(x)
        if sides(f) == {both}:
            first &= near(f, one)
        g = lambda x: one * x + bend(x)
        if near(g, one):
            second &= sides(g) == {both}
    return first, second
