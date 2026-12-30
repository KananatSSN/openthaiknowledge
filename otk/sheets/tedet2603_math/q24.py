"""ข้อ 24 — d · f is 2√2 · 0.64 ≈ 1.810, √5 · 0.81 ≈ 1.811 and π · 0.81: C, B, A. The answer is the option number.

``check`` compares the squares; r is the 0.64."""
from fractions import Fraction
from itertools import permutations
from math import pi, sqrt

PARAMS = {'r': 0.64}
ANSWER = 5
VARIANTS = [{'r': 0.8}]


def solve(r=0.64):
    v = {'A': 2 * sqrt(2) * r, 'B': sqrt(5) * 0.81, 'C': pi * 0.81}
    return ('ABC', 'BAC', 'BCA', 'CAB', 'CBA').index(''.join(sorted(v, key=v.get, reverse=True))) + 1


def check(r=0.64):
    k = round(100 * r)
    sq = {'A': 8 * k * k, 'B': 5 * 81 * 81, 'C': Fraction(355, 113) ** 2 * 81 * 81}
    order = max(permutations('ABC'), key=lambda p: sum((3 - i) * sorted(sq.values()).index(sq[x]) for i, x in enumerate(p)))
    return ('ABC', 'BAC', 'BCA', 'CAB', 'CBA').index(''.join(order)) + 1

