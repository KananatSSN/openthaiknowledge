"""ข้อ 12 — 2w + 2(w + 35) = 150 gives w = 20 and length 55: 1,100 square inches.

The answer is the area. ``check`` tries widths."""

from fractions import Fraction

PARAMS = {'more': 35, 'perim': 150}
ANSWER = 1100
VARIANTS = [{'more': 25}, {'perim': 170}, {'more': 10, 'perim': 100}]


def solve(more=35, perim=150):
    w = Fraction(perim - 2 * more, 4)
    v = w * (w + more)
    return int(v) if v.denominator == 1 else float(v)


def check(more=35, perim=150):
    w = next(w / 2 for w in range(1, 10 ** 4) if 2 * (w / 2) + 2 * (w / 2 + more) == perim)
    v = w * (w + more)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
