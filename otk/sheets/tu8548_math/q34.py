"""ข้อ 34 — with u = 2^(sin θ), 2u³ − 5u² + 4u − 1 = (u − 1)²(2u − 1) = 0: sin θ = 0 (θ = 0, π) or sin θ = −1 (θ = 3π/2); the sum is
5π/2.

The answer is the sum over π. ``solve`` finds rational roots; ``check`` uses numpy's roots and arcsin."""

from fractions import Fraction

PARAMS = {'coef': (2, -5, 4, -1)}
ANSWER = 2.5
VARIANTS = [{'coef': (2, -3, 1, 0)}, {'coef': (1, -6, 11, -6)}, {'coef': (4, -8, 5, -1)}]
TOL = 1e-6
NOTE = "Every variant's roots in u are 1, 2 or ½ or outside [½, 2], so θ is a multiple of π/2."


def solve(coef=(2, -5, 4, -1)):
    roots = set()
    for p in range(0, 9):
        for q in range(1, 9):
            u = Fraction(p, q)
            if sum(c * u ** (3 - i) for i, c in enumerate(coef)) == 0:
                roots.add(u)
    # sin θ = log2 u: u = ½ -> 3π/2; u = 1 -> 0 and π; u = 2 -> π/2
    table = {Fraction(1, 2): [Fraction(3, 2)], Fraction(1): [Fraction(0), Fraction(1)], Fraction(2): [Fraction(1, 2)]}
    tot = Fraction(0)
    for u in roots:
        if Fraction(1, 2) <= u <= 2:
            assert u in table
            tot += sum(table[u])
    return float(tot)


def check(coef=(2, -5, 4, -1)):
    import numpy as np
    import math
    us = {round(float(np.real(r)), 5) for r in np.roots(list(coef)) if abs(np.imag(r)) < 1e-4}
    thetas = set()
    for u in us:
        if u <= 0:
            continue
        s = math.log2(u)
        if -1 - 1e-9 <= s <= 1 + 1e-9:
            s = max(-1.0, min(1.0, s))
            a = math.asin(s)
            for t in (a, math.pi - a):
                t = round(t % (2 * math.pi), 6)
                thetas.add(0.0 if abs(t - round(2 * math.pi, 6)) < 1e-6 else t)
    return sum(thetas) / math.pi
