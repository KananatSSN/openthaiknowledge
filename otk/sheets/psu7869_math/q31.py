"""ข้อ 31 — the loop of radius 28 is 2·(22/7)·28 = 176 long; a circle of radius 7s (44s round) and a square of side s (4s round) use
48s = 176, so s = 11/3 and the square's area is 121/9.

The answer is the square's area (π = 22/7). ``check`` bisects s."""

from fractions import Fraction

PARAMS = {'R': 28, 'k': 7}
ANSWER = 121 / 9
VARIANTS = [{'k': 1}, {'R': 14}, {'R': 35, 'k': 2}]
TOL = 1e-9


def solve(R=28, k=7):
    L = 2 * Fraction(22, 7) * R
    s = L / (2 * Fraction(22, 7) * k + 4)
    return float(s * s)


def check(R=28, k=7):
    L = 2 * 22 / 7 * R
    lo, hi = 0.0, L
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 * 22 / 7 * k * m + 4 * m < L else (lo, m)
    return lo * lo
