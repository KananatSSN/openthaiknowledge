"""ข้อ 14 — 3,488 m = 3.488 km (option 3).

Each part is (amount, how many small units one of its unit holds). The answer is the distance in kilometres. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(3488, 1)], 'signs': [1], 'big': 1000}
ANSWER = 3.488
VARIANTS = [{'parts': [(2750, 1)]}, {'parts': [(12045, 1)]}, {'parts': [(806, 1)]}]


def solve(parts=[(3488, 1)], signs=[1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(3488, 1)], signs=[1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
