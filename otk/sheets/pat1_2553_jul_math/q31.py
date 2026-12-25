"""ข้อ 31 — an eigenvalue has λ + t²/λ = 0, λ = ±ti; A is real, so both are, and t = t² gives t = 1. Then (λ − 1/λ) = ±2i and the product is 4.

The question is det(A − ``k``t²A⁻¹) with k = 1. ``check`` takes real matrices that meet the condition."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 4
VARIANTS = [{'k': 0}, {'k': 2}, {'k': -3}]


def solve(k):
    return (1 + k) ** 2


def check(k):
    det = lambda M: M[0] * M[3] - M[1] * M[2]
    out = set()
    R = range(-3, 4)
    for a in R:
        for b in R:
            for c in R:
                for d in R:
                    t = a * d - b * c
                    if t:
                        inv = (Fraction(d, t), Fraction(-b, t), Fraction(-c, t), Fraction(a, t))
                        mix = lambda s: det([x + s * t * t * y for x, y in zip((a, b, c, d), inv)])
                        if mix(1) == 0:
                            out.add(mix(-k))
    return out.pop() if len(out) == 1 else None
