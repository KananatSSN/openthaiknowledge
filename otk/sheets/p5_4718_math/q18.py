"""ข้อ 18 — 2,095 g = 2.095 kg (option 4).

Each part is (amount, how many small units one of its unit holds). The answer is the weight in kilograms. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(2095, 1)], 'signs': [1], 'big': 1000}
ANSWER = 2.095
VARIANTS = [{'parts': [(2950, 1)]}, {'parts': [(1205, 1)]}, {'parts': [(875, 1)]}]


def solve(parts=[(2095, 1)], signs=[1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(2095, 1)], signs=[1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
