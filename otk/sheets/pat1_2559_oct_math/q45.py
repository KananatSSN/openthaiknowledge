"""ข้อ 45 — with base √2 + 1 > 1 the conditions are 2x + 3y ≤ 12 and 3x − 2y ≤ 5; the corners are (0, 0), (5/3, 0), (3, 2)
and (0, 4), and 2x + 5y is greatest at (0, 4): 20.

The bounds are m and n and the objective px + qy. ``check`` runs along x and takes the ends of the range of y."""
from fractions import Fraction

PARAMS = {'m': 12, 'n': 5, 'p': 2, 'q': 5}
ANSWER = 20
VARIANTS = [{'p': 5, 'q': 2}, {'m': 24}, {'p': 4, 'q': 1, 'm': 25}]


def solve(m, n, p, q):
    corners = ((0, 0), (Fraction(n, 3), 0), (Fraction(2 * m + 3 * n, 13), Fraction(3 * m - 2 * n, 13)), (0, Fraction(m, 3)))
    return max(p * x + q * y for x, y in corners)


def check(m, n, p, q):
    best = 0
    for k in range(0, 13 * 60 + 1):
        x = Fraction(k, 39)
        lo, hi = max(0, Fraction(3 * x - n) / 2), Fraction(m - 2 * x) / 3
        if lo <= hi:
            best = max(best, p * x + q * lo, p * x + q * hi)
    return best
