"""ข้อ 32 — Peter 2400 m, Jack 2850 m, so Meena runs (2400 + 2850)/2 − 25 = 2600 m.

The answer is Meena's distance. ``check`` converts from kilometres last."""

from fractions import Fraction

PARAMS = {'peter': (12, 5), 'more': 450, 'less': 25}
ANSWER = 2600
VARIANTS = [{'more': 600}, {'less': 50}, {'peter': (3, 2)}]


def solve(peter=(12, 5), more=450, less=25):
    p = Fraction(peter[0] * 1000, peter[1])
    v = (p + p + more) / 2 - less
    return int(v) if v.denominator == 1 else float(v)


def check(peter=(12, 5), more=450, less=25):
    p = peter[0] / peter[1]
    j = p + more / 1000
    v = ((p + j) / 2 - less / 1000) * 1000
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
