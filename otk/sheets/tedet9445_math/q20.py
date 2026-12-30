"""ข้อ 20 — 2e/3 − e + 2e/5 = 2 gives e = 30 and 12 faces. The answer is the option number.

``check`` tests the five regular solids; p is the number of sides of a face."""
from fractions import Fraction

PARAMS = {'p': 5}
ANSWER = 4
VARIANTS = [{'p': 3}]


def solve(p=5):
    e = 2 / (Fraction(2, 3) - 1 + Fraction(2, p))
    return {4: 1, 6: 2, 8: 3, 12: 4, 20: 5}[2 * e / p]


def check(p=5):
    solids = ((4, 6, 4), (8, 12, 6), (6, 12, 8), (20, 30, 12), (12, 30, 20))
    ok = [k for k, (v, e, f) in enumerate(solids, 1) if v - e + f == 2 and 3 * v == 2 * e and p * f == 2 * e]
    return ok[0] if len(ok) == 1 else None

