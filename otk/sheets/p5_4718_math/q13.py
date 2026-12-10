"""ข้อ 13 — 7 cm 8 mm = 78 mm = 7.8 cm (option 4).

Each part is (amount, how many small units one of its unit holds). The answer is the height in centimetres (10 mm = 1 cm). ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(7, 10), (8, 1)], 'signs': [1, 1], 'big': 10}
ANSWER = 7.8
VARIANTS = [{'parts': [(7, 10), (3, 1)]}, {'parts': [(12, 10), (5, 1)]}, {'parts': [(4, 10), (9, 1)]}]


def solve(parts=[(7, 10), (8, 1)], signs=[1, 1], big=10):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(7, 10), (8, 1)], signs=[1, 1], big=10):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
