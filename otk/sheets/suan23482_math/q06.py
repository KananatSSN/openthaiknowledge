"""ข้อ 6 — the sides are 12 and 30 (area 360); a length of 48 needs a width of 7.5, so the width drops by 4.5 cm.

The answer is the reduction. ``check`` tries widths in tenths."""

from fractions import Fraction

PARAMS = {'perim': 84, 'r': (2, 5), 'up': 60}
ANSWER = 4.5
VARIANTS = [{'up': 50}, {'perim': 56}, {'r': (1, 2), 'up': 20}]
TOL = 1e-6


def solve(perim=84, r=(2, 5), up=60):
    k = Fraction(perim, 2 * sum(r))
    w, ln = r[0] * k, r[1] * k
    new_w = w * ln / (ln * (1 + Fraction(up, 100)))
    return float(w - new_w)


def check(perim=84, r=(2, 5), up=60):
    k = perim / (2 * sum(r))
    w, ln = r[0] * k, r[1] * k
    nl = ln * (1 + up / 100)
    lo, hi = 0.0, w
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * nl < w * ln else (lo, m)
    return round(w - lo, 9)
