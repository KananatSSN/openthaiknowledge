"""ข้อ 25 — 3, 6, 6 and 4.

``check`` compares numerators; u is the 47."""
from fractions import Fraction

PARAMS = {'u': 47}
ANSWER = 19
VARIANTS = [{'u': 45}]


def solve(u=47):
    return sum(Fraction(24, 7) < a + Fraction(b, 7) < Fraction(u, 7) for a in range(1, 7) for b in range(1, 7))


def check(u=47):
    return len([n for n in range(25, u) if 1 <= n // 7 <= 6 and n % 7])

