"""ข้อ 17 — AB = 70 and BC = 42, with B = 14.

``check`` tries all A, B and C; n is the 35."""
from fractions import Fraction

PARAMS = {'n': 35}
ANSWER = 210
VARIANTS = [{'n': 28}]


def solve(n=35):
    best = min((2 * n // B + B + 42 // B, 2 * n // B * B * (42 // B)) for B in range(1, 43) if 42 % B == 0 and 2 * n % B == 0)
    return best[1]


def check(n=35):
    ok = []
    for A in range(1, 2 * n + 1):
        for C in range(1, 43):
            B = n / Fraction(A, 2)
            if B.denominator == 1 and Fraction(B, 3) / Fraction(2, C) == 7:
                ok.append((A + B + C, A * B * C))
    return min(ok)[1]

