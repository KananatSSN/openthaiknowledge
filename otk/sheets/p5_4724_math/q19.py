"""ข้อ 19 — 3,225 g + 1,784 g − 1.67 kg = 3,339 g = 3.339 kg (option 4).

Each part is (amount, how many small units one of its unit holds). The answer is what is left in kilograms. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(3225, 1), (1784, 1), (1.67, 1000)], 'signs': [1, 1, -1], 'big': 1000}
ANSWER = 3.339
VARIANTS = [{'parts': [(3225, 1), (1784, 1), (2.05, 1000)]}, {'parts': [(2500, 1), (1250, 1), (1.67, 1000)]}, {'parts': [(1800, 1), (950, 1), (0.875, 1000)]}]


def solve(parts=[(3225, 1), (1784, 1), (1.67, 1000)], signs=[1, 1, -1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(3225, 1), (1784, 1), (1.67, 1000)], signs=[1, 1, -1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
