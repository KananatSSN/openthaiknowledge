"""ข้อ 29 — DF = DC/8.

``check`` uses a rectangle with whole sides; r is the 24."""
from fractions import Fraction

PARAMS = {'r': 24}
ANSWER = 7
VARIANTS = [{'r': 12}]


def solve(r=24):
    f = Fraction(2, r) / Fraction(2, 3)          # DF as a part of DC
    return (1 - f) / f


def check(r=24):
    w, h = 3, 8 * r
    for df in range(1, h):
        if Fraction(2 * df, 2) * r == w * h:
            return Fraction(h - df, df)
    return None

