"""ข้อ 13 — z⁹ = w with w² − w − 2 = 0, so z⁹ = 2 or −1; a 12th root of unity has |z| = 1, so z⁹ = −1. With
z = cis(2πk/12), 9k/12 must be ½ mod 1: k = 2, 6, 10 — three elements.

A = {z | zᵐ = 1}, B = {z | z²ᵉ − zᵉ − 2 = 0}. ``check`` evaluates B's polynomial at each m-th root of unity numerically."""
import cmath
from fractions import Fraction

PARAMS = {'m': 12, 'e': 9}
ANSWER = 3
VARIANTS = [{'m': 18}, {'m': 10, 'e': 5}, {'m': 8, 'e': 6}]


def solve(m=12, e=9):
    # zᵉ ∈ {2, −1}; only −1 (half a turn) is on the unit circle
    return sum(1 for k in range(m) if Fraction(e * k, m) % 1 == Fraction(1, 2))


def check(m=12, e=9):
    count = 0
    for k in range(m):
        z = cmath.exp(2j * cmath.pi * k / m)
        if abs(z ** (2 * e) - z ** e - 2) < 1e-9:
            count += 1
    return count
