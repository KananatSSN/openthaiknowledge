"""ข้อ 2.5 — roots r and 2r with 3r = 6 give r = 2, so k = 2r² = 8.

The answer is k for x² − sx + k and ratio q. ``check`` scans k."""

from fractions import Fraction

PARAMS = {'s': 6, 'q': 2}
ANSWER = 8
VARIANTS = [{'s': 9}, {'q': 3, 's': 8}, {'s': 12}]


def solve(s=6, q=2):
    r = Fraction(s, 1 + q)
    v = q * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(s=6, q=2):
    import math
    for k10 in range(-100000, 100001):
        k = k10 / 100
        d = s * s - 4 * k
        if d >= 0:
            a, b = (s - math.sqrt(d)) / 2, (s + math.sqrt(d)) / 2
            if abs(b - q * a) < 1e-9 or abs(a - q * b) < 1e-9:
                return int(round(k)) if abs(k - round(k)) < 1e-9 else k
    return None
