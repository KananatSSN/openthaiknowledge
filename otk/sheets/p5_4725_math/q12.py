"""ข้อ 12 — 2.3 kg = 2,300 g (option 1).

Each part is (amount, how many small units one of its unit holds). The answer is the weight in grams. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(2.3, 1000)], 'signs': [1], 'big': 1}
ANSWER = 2300
VARIANTS = [{'parts': [(0.23, 1000)]}, {'parts': [(12.05, 1000)]}, {'parts': [(4.875, 1000)]}]


def solve(parts=[(2.3, 1000)], signs=[1], big=1):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(2.3, 1000)], signs=[1], big=1):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
