"""ข้อ 35 — (1/3)·15·7 = 35 cm³ of water spills (option 1).

The answer is the volume for base area A and height h. ``check`` sums thin slices."""

from fractions import Fraction

PARAMS = {'A': 15, 'h': 7}
ANSWER = 35
VARIANTS = [{'h': 9}, {'A': 24}, {'A': 30, 'h': 5}]
TOL = 1e-6


def solve(A=15, h=7):
    v = Fraction(A * h, 3)
    return int(v) if v.denominator == 1 else float(v)


def check(A=15, h=7):
    N = 100000
    v = sum(A * (1 - (i + 0.5) / N) ** 2 * (h / N) for i in range(N))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
