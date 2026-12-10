"""ข้อ 32 — Peter 1200 m, Jack 550 m, so Meena (1200 + 550)/2 + 25 = 900 m.

The answer is Meena's distance. ``check`` converts from kilometres last."""

from fractions import Fraction

PARAMS = {'peter': (6, 5), 'less': 650, 'more': 25}
ANSWER = 900
VARIANTS = [{'less': 400}, {'more': 50}, {'peter': (3, 2)}]


def solve(peter=(6, 5), less=650, more=25):
    p = Fraction(peter[0] * 1000, peter[1])
    v = (p + p - less) / 2 + more
    return int(v) if v.denominator == 1 else float(v)


def check(peter=(6, 5), less=650, more=25):
    p = peter[0] / peter[1]
    j = p - less / 1000
    v = ((p + j) / 2 + more / 1000) * 1000
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
