"""ข้อ 15 — 575 cm − 2.10 m − 155 cm = 210 cm = 2.10 m (option 2).

Each part is (amount, how many small units one of its unit holds). The answer is the third piece in metres. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(575, 1), (2.1, 100), (155, 1)], 'signs': [1, -1, -1], 'big': 100}
ANSWER = 2.1
VARIANTS = [{'parts': [(600, 1), (2.1, 100), (155, 1)]}, {'parts': [(575, 1), (1.85, 100), (155, 1)]}, {'parts': [(480, 1), (1.25, 100), (95, 1)]}]


def solve(parts=[(575, 1), (2.1, 100), (155, 1)], signs=[1, -1, -1], big=100):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(575, 1), (2.1, 100), (155, 1)], signs=[1, -1, -1], big=100):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
