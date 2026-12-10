"""ข้อ 16 — 6.3 m + 2.62 m = 8.92 m = 892 cm (option 3).

Each part is (amount, how many small units one of its unit holds). The answer is the total in centimetres. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(6.3, 100), (2.62, 100)], 'signs': [1, 1], 'big': 1}
ANSWER = 892
VARIANTS = [{'parts': [(6.3, 100), (1.75, 100)]}, {'parts': [(4.05, 100), (2.62, 100)]}, {'parts': [(0.8, 100), (12.15, 100)]}]


def solve(parts=[(6.3, 100), (2.62, 100)], signs=[1, 1], big=1):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(6.3, 100), (2.62, 100)], signs=[1, 1], big=1):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
