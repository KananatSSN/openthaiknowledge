"""ข้อ 21 — tan 30° = cot 60°, so both entries are t and det A = 3t = 9: t = 3.

``check`` finds x by halving and multiplies A by the inverse."""
from fractions import Fraction as F
from math import pi, tan

PARAMS = {'det': 9}
ANSWER = '2/9, 1/9, -1/3, 1/3'
VARIANTS = [{'det': 6}, {'det': 3}]


def solve(det=9):
    t = F(det, 3)
    return ', '.join(str(F(v) / det) for v in (2, 1, -t, t))


def check(det=9):
    lo, hi = -50.0, 50.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 * tan(pi / 6) ** x + (1 / tan(pi / 3)) ** x > det else (lo, x)
    t = round(tan(pi / 6) ** lo)
    span = [F(p, det) for p in range(-20, 21)]
    rows = [next((p, q) for p in span for q in span if p * t + q * t == e and -p + 2 * q == 1 - e) for e in (1, 0)]
    return ', '.join(str(v) for row in rows for v in row)
