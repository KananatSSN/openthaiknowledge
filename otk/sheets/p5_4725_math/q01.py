"""ข้อ 1 — 9/7 < 1 5/7 = 12/7 is the true comparison (option 3); 7/4 < 2 1/4, 12/5 = 2 2/5 and 6 4/9 = 58/9 ≠ 24/9.

Each option is (left, relation, right), each side a mixed number (whole, numerator, denominator). The answer is the 1-based option that is true. ``check`` cross-multiplies in integers."""

from fractions import Fraction

PARAMS = {'opts': [((0, 7, 4), '>', (2, 1, 4)), ((0, 12, 5), '!=', (2, 2, 5)), ((0, 9, 7), '<', (1, 5, 7)), ((6, 4, 9), '==', (0, 24, 9))]}
ANSWER = 3
VARIANTS = [{'opts': [((0, 9, 7), '<', (1, 5, 7)), ((0, 7, 4), '>', (2, 1, 4)), ((0, 12, 5), '!=', (2, 2, 5)), ((6, 4, 9), '==', (0, 24, 9))]}, {'opts': [((0, 11, 4), '>', (2, 1, 4)), ((0, 12, 5), '!=', (2, 2, 5)), ((0, 13, 7), '<', (1, 5, 7)), ((6, 4, 9), '==', (0, 24, 9))]}, {'opts': [((0, 7, 4), '>', (2, 1, 4)), ((0, 12, 5), '!=', (2, 2, 5)), ((0, 15, 7), '<', (1, 5, 7)), ((2, 6, 9), '==', (0, 24, 9))]}]


def solve(opts=[((0, 7, 4), '>', (2, 1, 4)), ((0, 12, 5), '!=', (2, 2, 5)), ((0, 9, 7), '<', (1, 5, 7)), ((6, 4, 9), '==', (0, 24, 9))]):
    def val(m):
        return m[0] + Fraction(m[1], m[2])
    ok = []
    for i, (a, r, b) in enumerate(opts):
        x, y = val(a), val(b)
        if {"<": x < y, ">": x > y, "==": x == y, "!=": x != y}[r]:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None


def check(opts=[((0, 7, 4), '>', (2, 1, 4)), ((0, 12, 5), '!=', (2, 2, 5)), ((0, 9, 7), '<', (1, 5, 7)), ((6, 4, 9), '==', (0, 24, 9))]):
    good = []
    for i, (a, r, b) in enumerate(opts):
        p, q = (a[0] * a[2] + a[1]) * b[2], (b[0] * b[2] + b[1]) * a[2]
        holds = (r == "<" and p < q) or (r == ">" and p > q) or (r == "==" and p == q) or (r == "!=" and p != q)
        if holds:
            good.append(i + 1)
    return good[0] if len(good) == 1 else None
