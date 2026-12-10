"""ข้อ 15 — 2(L + W) = 36 and W = L − 4 give L = 11, W = 7, so the area is 77 (option 4).

The answer is the area for perimeter P and gap g. ``check`` tries widths."""

from fractions import Fraction

PARAMS = {'P': 36, 'g': 4}
ANSWER = 77
VARIANTS = [{'P': 40}, {'g': 2}, {'P': 52, 'g': 6}]


def solve(P=36, g=4):
    L = Fraction(P + 2 * g, 4)
    v = L * (L - g)
    return int(v) if v.denominator == 1 else float(v)


def check(P=36, g=4):
    for W in range(1, P):
        L = W + g
        if 2 * (L + W) == P:
            return L * W
    return None
