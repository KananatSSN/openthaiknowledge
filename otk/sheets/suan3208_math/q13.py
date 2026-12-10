"""ข้อ 13 — 23B = 4577 gives B = 199, Δ = 159 and Δ/3 = 53.

The answer is Δ/3. ``check`` tries Δ."""

from fractions import Fraction

PARAMS = {'base': 40, 'c': 23, 'prod': 4577}
ANSWER = 53
VARIANTS = [{'base': 43}, {'prod': 4646}, {'base': 10, 'c': 7, 'prod': 196}]


def solve(base=40, c=23, prod=4577):
    v = (Fraction(prod, c) - base) / 3
    return int(v) if v.denominator == 1 else float(v)


def check(base=40, c=23, prod=4577):
    d = next(d for d in range(-10 ** 4, 10 ** 4) if c * (base + d) == prod)
    return d // 3 if d % 3 == 0 else d / 3
