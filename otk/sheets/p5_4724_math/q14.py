"""ข้อ 14 — 5.28 − 1.82 − 1.73 = 1.73 m = 173 cm (option 3).

Each part is (amount, how many small units one of its unit holds). The answer is what is left in centimetres. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(5.28, 100), (1.82, 100), (1.73, 100)], 'signs': [1, -1, -1], 'big': 1}
ANSWER = 173
VARIANTS = [{'parts': [(6.0, 100), (1.82, 100), (1.73, 100)]}, {'parts': [(5.28, 100), (2.05, 100), (1.73, 100)]}, {'parts': [(4.5, 100), (0.95, 100), (1.2, 100)]}]


def solve(parts=[(5.28, 100), (1.82, 100), (1.73, 100)], signs=[1, -1, -1], big=1):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(5.28, 100), (1.82, 100), (1.73, 100)], signs=[1, -1, -1], big=1):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
