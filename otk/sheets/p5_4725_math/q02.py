"""ข้อ 2 — the four differences are 1 7/12, 2 26/63, 1 23/40 and 1 41/42; 5 6/7 − 3 4/9 = 2 26/63 is the largest (option 2).

Each option is (minuend, subtrahend) as mixed numbers (whole, numerator, denominator). The answer is the 1-based option with the largest result. ``check`` compares the differences pairwise by cross-multiplication."""

from fractions import Fraction

PARAMS = {'opts': [((4, 1, 3), (2, 3, 4)), ((5, 6, 7), (3, 4, 9)), ((7, 3, 8), (5, 4, 5)), ((9, 1, 7), (7, 1, 6))]}
ANSWER = 2
VARIANTS = [{'opts': [((5, 6, 7), (3, 4, 9)), ((4, 1, 3), (2, 3, 4)), ((7, 3, 8), (5, 4, 5)), ((9, 1, 7), (7, 1, 6))]}, {'opts': [((4, 1, 3), (2, 3, 4)), ((5, 6, 7), (3, 4, 9)), ((7, 3, 8), (5, 4, 5)), ((9, 1, 7), (6, 1, 6))]}, {'opts': [((6, 1, 3), (2, 3, 4)), ((5, 6, 7), (3, 4, 9)), ((7, 3, 8), (5, 4, 5)), ((9, 1, 7), (7, 1, 6))]}]


def solve(opts=[((4, 1, 3), (2, 3, 4)), ((5, 6, 7), (3, 4, 9)), ((7, 3, 8), (5, 4, 5)), ((9, 1, 7), (7, 1, 6))]):
    d = [a[0] + Fraction(a[1], a[2]) - b[0] - Fraction(b[1], b[2]) for a, b in opts]
    return d.index(max(d)) + 1


def check(opts=[((4, 1, 3), (2, 3, 4)), ((5, 6, 7), (3, 4, 9)), ((7, 3, 8), (5, 4, 5)), ((9, 1, 7), (7, 1, 6))]):
    def diff(a, b):
        return ((a[0] * a[2] + a[1]) * b[2] - (b[0] * b[2] + b[1]) * a[2], a[2] * b[2])
    ds = [diff(a, b) for a, b in opts]
    for i, (p, q) in enumerate(ds):
        if all(p * s >= r * q for r, s in ds):
            return i + 1
    return None
