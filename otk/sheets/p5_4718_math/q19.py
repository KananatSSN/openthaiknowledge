"""ข้อ 19 — 2,423 g + 3.704 kg + 1,598 g = 7,725 g = 7.725 kg (option 2).

Each part is (amount, how many small units one of its unit holds). The answer is the total weight in kilograms. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(2423, 1), (3.704, 1000), (1598, 1)], 'signs': [1, 1, 1], 'big': 1000}
ANSWER = 7.725
VARIANTS = [{'parts': [(2423, 1), (2.704, 1000), (1598, 1)]}, {'parts': [(1250, 1), (3.5, 1000), (875, 1)]}, {'parts': [(980, 1), (1.025, 1000), (2340, 1)]}]


def solve(parts=[(2423, 1), (3.704, 1000), (1598, 1)], signs=[1, 1, 1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(2423, 1), (3.704, 1000), (1598, 1)], signs=[1, 1, 1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
