"""ข้อ 17 — 2,175 g = 2.175 kg (option 2).

Each part is (amount, how many small units one of its unit holds). The answer is the weight in kilograms. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(2175, 1)], 'signs': [1], 'big': 1000}
ANSWER = 2.175
VARIANTS = [{'parts': [(1750, 1)]}, {'parts': [(925, 1)]}, {'parts': [(12040, 1)]}]


def solve(parts=[(2175, 1)], signs=[1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(2175, 1)], signs=[1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
