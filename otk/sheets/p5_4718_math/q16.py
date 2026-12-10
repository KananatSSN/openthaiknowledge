"""ข้อ 16 — 1 m 25 cm + 80 cm = 205 cm = 2.05 m (option 3).

Each part is (amount, how many small units one of its unit holds). The answer is the total length in metres. ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(1, 100), (25, 1), (80, 1)], 'signs': [1, 1, 1], 'big': 100}
ANSWER = 2.05
VARIANTS = [{'parts': [(1, 100), (25, 1), (65, 1)]}, {'parts': [(2, 100), (40, 1), (75, 1)]}, {'parts': [(1, 100), (5, 1), (98, 1)]}]


def solve(parts=[(1, 100), (25, 1), (80, 1)], signs=[1, 1, 1], big=100):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(1, 100), (25, 1), (80, 1)], signs=[1, 1, 1], big=100):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
