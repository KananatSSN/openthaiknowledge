"""ข้อ III.1 — a/b + 14b/(9a) = (9a² + 14b²)/(9ab) whole with gcd(a, b) = 1: b | 9a² gives b | 9, a | 14b² gives a | 14; testing leaves b = ±3
and a ∈ {±1, ±2, ±7, ±14}: 16 pairs (4 with a, b > 0).

The answer is the number of integer pairs. ``solve`` tests the divisor candidates; ``check`` searches |a|, |b| ≤ 300.
"""

from fractions import Fraction
from math import gcd

PARAMS = {"p": 14, "q": 9}
ANSWER = 16
VARIANTS = [{"p": 1, "q": 1}, {"p": 6}, {"p": 10, "q": 4}]
NOTE = "Counted over all signs (16 pairs); with positive a, b the pairs are (1, 3), (2, 3), (7, 3), (14, 3)."


def _ok(a, b, p, q):
    return gcd(a, b) == 1 and (Fraction(a, b) + Fraction(p * b, q * a)).denominator == 1


def solve(p=14, q=9):
    da = [d for d in range(1, p + 1) if p % d == 0]
    db = [d for d in range(1, q + 1) if q % d == 0]
    return sum(1 for a in da for b in db for sa in (1, -1) for sb in (1, -1) if _ok(sa * a, sb * b, p, q))


def check(p=14, q=9):
    R = range(-300, 301)
    return sum(1 for a in R for b in R if a and b and _ok(a, b, p, q))
