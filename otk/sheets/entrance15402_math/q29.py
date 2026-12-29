"""ข้อ 29 — a₁₁ = −a₁₁ and a₂₂ = −a₂₂ make both 0, and a₂₁ = −a₁₂.

``check`` finds all such matrices with small whole numbers."""
from itertools import product

PARAMS = {'s': -1}                              # Aᵗ = sA
ANSWER = '3'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '3' if s == -1 else '5'


def check(s=-1):
    M = [m for m in product(range(-3, 4), repeat=4) if (m[0], m[2], m[1], m[3]) == tuple(s * x for x in m)]
    t = (lambda a, b, c, d: b == c and a == d == 0, lambda a, b, c, d: b == c and a != d,
         lambda a, b, c, d: b == -c and a == d == 0, lambda a, b, c, d: b == -c and a != d)
    return ', '.join(str(i) for i, f in enumerate(t, 1) if all(f(*m) for m in M)) or '5'
