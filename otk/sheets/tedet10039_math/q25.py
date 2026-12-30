"""ข้อ 25 — 1.1 · 1.2 = 1.32.

``check`` counts downloads from 1,000 on; r is the second rate."""
from fractions import Fraction

PARAMS = {'r': 20}
ANSWER = 32
VARIANTS = [{'r': 30}]


def solve(r=20):
    return Fraction(110 * (100 + r), 100) - 100


def check(r=20):
    n = 1000
    n += n // 10
    n += n * r // 100
    return (n - 1000) / 10

