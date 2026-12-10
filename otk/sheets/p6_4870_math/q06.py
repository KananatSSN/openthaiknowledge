"""ข้อ 6 — 500 ÷ 20 = 25 m (option 4).

The answer is the other side. ``check`` tries widths."""

from fractions import Fraction

PARAMS = {'A': 500, 'L': 20}
ANSWER = 25
VARIANTS = [{'A': 600}, {'L': 25}, {'A': 84, 'L': 12}]


def solve(A=500, L=20):
    v = Fraction(A, L)
    return int(v) if v.denominator == 1 else float(v)


def check(A=500, L=20):
    for w in range(1, 100000):
        if w * L == A:
            return w
    return A / L
