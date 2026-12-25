"""ข้อ 17 — 4xr = x + 3xr² gives (3r − 1)(r − 1) = 0, and r ≠ 1: r = ⅓.

The arithmetic sequence is x, ``m``y, (2m − 1)z with m = 2. ``check`` tries fractions for r."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = Fraction(1, 3)
VARIANTS = [{'m': 3}, {'m': 4}, {'m': -1}]


def solve(m):
    return Fraction(1, 2 * m - 1)


def check(m):
    out = set()
    for q in range(1, 25):
        for p in range(-2 * q, 2 * q + 1):
            r = Fraction(p, q)
            if r not in (0, 1):
                x, y, z = 1, r, r * r
                if m * y - x == (2 * m - 1) * z - m * y:
                    out.add(r)
    return out.pop() if len(out) == 1 else None
