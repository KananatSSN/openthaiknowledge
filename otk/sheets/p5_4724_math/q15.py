"""ข้อ 15 — 872 m = 0.872 km (option 1).

Each part is (amount, how many small units one of its unit holds). The answer is the length in kilometres. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(872, 1)], 'signs': [1], 'big': 1000}
ANSWER = 0.872
VARIANTS = [{'parts': [(1250, 1)]}, {'parts': [(87, 1)]}, {'parts': [(4005, 1)]}]


def solve(parts=[(872, 1)], signs=[1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(872, 1)], signs=[1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
