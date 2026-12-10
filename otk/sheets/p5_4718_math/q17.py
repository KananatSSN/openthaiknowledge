"""ข้อ 17 — 3 kg 7 ขีด + 600 g = 4,300 g = 4.3 kg (option 3).

Each part is (amount, how many small units one of its unit holds). The answer is the total weight in kilograms (1 ขีด = 100 g). ``check`` totals whole small units in integers and splits off the big units with divmod."""

from fractions import Fraction

PARAMS = {'parts': [(3, 1000), (7, 100), (600, 1)], 'signs': [1, 1, 1], 'big': 1000}
ANSWER = 4.3
VARIANTS = [{'parts': [(3, 1000), (2, 100), (600, 1)]}, {'parts': [(2, 1000), (9, 100), (450, 1)]}, {'parts': [(5, 1000), (5, 100), (725, 1)]}]


def solve(parts=[(3, 1000), (7, 100), (600, 1)], signs=[1, 1, 1], big=1000):
    v = sum(s * Fraction(str(a)) * f for s, (a, f) in zip(signs, parts)) / big
    return int(v) if v.denominator == 1 else float(v)


def check(parts=[(3, 1000), (7, 100), (600, 1)], signs=[1, 1, 1], big=1000):
    t = sum(s * round(a * f) for s, (a, f) in zip(signs, parts))
    q, r = divmod(t, big)
    return q + r / big if r else q
