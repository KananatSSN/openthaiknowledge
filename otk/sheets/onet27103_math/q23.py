"""ข้อ 23 — r⁵ = −24/768 = −1/32, so r = −1/2 and |aₙ| = 1536/2ⁿ⁻¹, below 1 from n = 12.

``check`` writes the terms."""
from fractions import Fraction

PARAMS = {'a2': 768, 'a7': -24, 'under': 1}
ANSWER = 12
VARIANTS = [{'under': 10}, {'a2': 1536, 'a7': -48}, {'a2': 96, 'a7': -3}]


def solve(a2=768, a7=-24, under=1):
    r = next(s * Fraction(p, q) for q in range(1, 20) for p in range(1, 20) for s in (1, -1)
             if (s * Fraction(p, q)) ** 5 == Fraction(a7, a2))
    n = 1
    while abs(a2 * r ** (n - 2)) >= under:
        n += 1
    return n


def check(a2=768, a7=-24, under=1):
    size = (abs(a7) / a2) ** 0.2
    term, n = a2 / size, 1
    while term >= under - 1e-9:
        term, n = term * size, n + 1
    return n
