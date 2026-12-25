"""ข้อ 3 — A: for x ≤ −1/3 the inequality is 3 − 5x > −6x − 2, x > −5; between −1/3 and 1 it is 3 − 5x > 6x + 2, x < 1/11. So
A = {−4, −3, −2, −1, 0}. B = (−2, 0) without −1 has no whole number, so A − B has 5 members: choice 1.

The numbers are 3 = ``p``, 2 = ``q``. The answer lists the true choices. ``check`` uses quarter steps for B."""
from fractions import Fraction
from math import ceil, floor

PARAMS = {'p': 3, 'q': 2}
ANSWER = (1,)
VARIANTS = [{'p': 4}, {'p': 5}, {'p': 2}]


def solve(p, q):
    # p|x − 1| − 2x > q|3x + 1|: solve on each of the three pieces
    A = set()
    for lo, hi, s, t in ((-10 ** 3, Fraction(-1, 3), -1, -1), (Fraction(-1, 3), 1, -1, 1), (1, 10 ** 3, 1, 1)):
        m, c = p * s - 2 - 3 * q * t, -p * s - q * t       # the piece reads m·x + c > 0
        if m > 0:
            lo = max(lo, Fraction(-c, m) + Fraction(1, 10 ** 6))
        elif m < 0:
            hi = min(hi, Fraction(-c, m) - Fraction(1, 10 ** 6))
        elif c <= 0:
            continue
        A |= set(range(ceil(lo), floor(hi) + 1))
    # B holds no whole number and is not empty
    return tuple(i for i, ok in enumerate((len(A) == 5, False, False, not A), 1) if ok)


def check(p, q):
    A = {4 * x for x in range(-300, 300) if p * abs(x - 1) - 2 * x > q * abs(3 * x + 1)}
    B = {k for k in range(-1200, 1200) if k * (k + 8) * (k + 4) ** 2 < 0}
    rows = (len(A - B) == 5, A | B == A, len(A & B) == 1, (A - B) | (B - A) == B)
    return tuple(i for i, ok in enumerate(rows, 1) if ok)
